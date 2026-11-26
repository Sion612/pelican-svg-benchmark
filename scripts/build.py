"""Validate local artifacts and build a dependency-free, static gallery."""
import hashlib
import html
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / 'manifest.json').read_text(encoding='utf-8'))
ns = '{http://www.w3.org/2000/svg}'

def esc(value):
    return html.escape(str(value), quote=True)

def local_file(value):
    path = (ROOT / value).resolve()
    if ROOT not in path.parents or not path.is_file():
        raise ValueError(f'Invalid file reference: {value}')
    return path

def check_urls(value, svg, references):
    """Collect local paint/filter references and reject external URL values."""
    for match in re.finditer(r'url\(\s*([\'\"]?)(.*?)\1\s*\)', value, re.I | re.S):
        target = match.group(2).strip()
        if not target.startswith('#'):
            raise ValueError(f'External URL: {svg}')
        references.add(target[1:])

def without_css_comments(value):
    return re.sub(r'/\*.*?\*/', '', value, flags=re.S)

cards = []
stats = []
seen = set()
for entry in manifest['entries']:
    ident = entry['id']
    if ident in seen:
        raise ValueError(f'Duplicate entry: {ident}')
    seen.add(ident)
    svg = local_file(entry['svg'])
    if entry.get('raw_response'):
        local_file(entry['raw_response'])
    data = svg.read_bytes()
    # No embedded scripts or external URLs in publishable SVGs.
    if re.search(rb'<!DOCTYPE|<!ENTITY', data, re.I):
        raise ValueError(f'DTD not allowed: {svg}')
    tree = ET.fromstring(data)
    if tree.tag != ns + 'svg':
        raise ValueError(f'Not an SVG: {svg}')
    ids = set()
    references = set()
    css_parts = []
    for el in tree.iter():
        tag = el.tag.split('}')[-1].lower()
        if tag in {'script','foreignobject'}:
            raise ValueError(f'Active content requires manual review: {svg}')
        if 'id' in el.attrib:
            value = el.attrib['id']
            if value in ids:
                raise ValueError(f'Duplicate SVG id {value!r}: {svg}')
            ids.add(value)
        if tag == 'style':
            css_parts.append(without_css_comments(''.join(el.itertext())))
        for key, value in el.attrib.items():
            name = key.split('}')[-1].lower()
            if name.startswith('on') or (name == 'href' and not value.startswith('#')):
                raise ValueError(f'External reference or event handler: {svg}')
            if name == 'href':
                references.add(value[1:])
            if name == 'style':
                css_parts.append(without_css_comments(value))
            check_urls(value, svg, references)
    css = '\n'.join(css_parts)
    if re.search(r'@import\b', css, re.I):
        raise ValueError(f'External CSS import: {svg}')
    check_urls(css, svg, references)
    missing = references - ids
    if missing:
        raise ValueError(f'Missing SVG ids {sorted(missing)!r}: {svg}')
    count = sum(el.tag in {ns+x for x in ('animate','animateTransform','animateMotion','set')} for el in tree.iter())
    keyframes = re.findall(r'@(?:-\w+-)?keyframes\s+([-\w]+)\s*\{', css, re.I)
    declarations = re.findall(r'(?:^|[;{])\s*(?:-\w+-)?animation(?:-name)?\s*:\s*([^;{}]+)', css, re.I | re.M)
    # Source-level declaration detection; reduced-motion overrides remain intact.
    has_css_animation = any(value.strip().lower() not in {'none', 'initial', 'inherit', 'unset', 'revert'} for value in declarations)
    animation_types = (['SMIL'] if count else []) + (['CSS'] if has_css_animation else [])
    animation_label = ' + '.join(animation_types) + ' animation' if animation_types else 'Static'
    dimensions = f'{tree.get("width", "?")} × {tree.get("height", "?")}'
    # animation_elements is retained as a compatibility alias for the SMIL count.
    stats.append({'id':ident,'dimensions':dimensions,'viewBox':tree.get('viewBox'),'bytes':len(data),'animation_elements':count,'smil_animation_elements':count,'css_keyframes':len(keyframes),'has_css_animation':has_css_animation,'animation_types':animation_types,'xml_well_formed':True,'local_references_valid':True,'sha256':hashlib.sha256(data).hexdigest()})
    effort = entry.get('effort') or ('Highest available (reported)' if entry.get('highest_available_effort_reported') else 'Effort unconfirmed')
    interface = entry.get('interface') or 'Interface unconfirmed'
    rawlink = f'<a class="reveal" href="{esc(entry["raw_response"])}">Original response</a>' if entry.get('raw_response') else ''
    notes = f'<p class="reveal note">{esc(entry["notes"])}</p>' if entry.get('notes') else ''
    cards.append(f'''<article class="entry"><div class="entry-head"><span class="num">{esc(ident)}</span><div><h2 class="reveal">{esc(entry['label'])}</h2><h2 class="blind-only">Entry {esc(ident)}</h2><p class="reveal meta">{esc(interface)} · {esc(effort)}</p></div></div><div class="art"><img src="{esc(entry['svg'])}" alt="Pelican riding a bicycle, entry {esc(ident)}" width="800" height="600"></div><div class="facts"><span>{esc(dimensions)}</span><span>{esc(animation_label)}</span><span>{len(data)/1024:.1f} KiB</span></div>{notes}<div class="links"><a href="{esc(entry['svg'])}" target="_blank" rel="noopener">Open SVG</a><a href="{esc(entry['svg'])}" download>Download SVG</a>{rawlink}</div></article>''')

(ROOT/'artifact-metadata.json').write_text(json.dumps(stats,indent=2)+'\n',encoding='utf-8')
prompt = manifest['protocol']['prompt']
if not isinstance(prompt, str) or not prompt.strip():
    raise ValueError('protocol.prompt must contain the original prompt')
page = '''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Pelican SVG Benchmark</title><style>
:root{color-scheme:light;--ink:#19232d;--muted:#566574;--line:#d8e1e7;--paper:#fff;--back:#f4f6f8;--accent:#1d5262}*{box-sizing:border-box}body{margin:0;background:var(--back);color:var(--ink);font:15px/1.55 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}main{max-width:1440px;margin:auto;padding:40px 32px 48px}header{border-bottom:1px solid var(--line);padding-bottom:23px;margin-bottom:20px}.eyebrow{font-size:12px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:var(--accent)}h1{font-size:clamp(32px,5vw,54px);line-height:1.12;margin:10px 0 12px;letter-spacing:-.035em}header p{max-width:850px;margin:8px 0;color:var(--muted)}.notice{font-size:13px;color:var(--muted);max-width:900px}.prompt{margin:18px 0 0;padding:14px 18px;background:#eaf0f3;border-left:3px solid var(--accent);border-radius:0 6px 6px 0}.prompt p{margin:5px 0 0;color:var(--ink);white-space:pre-wrap}.toolbar{display:flex;align-items:center;justify-content:space-between;gap:15px;flex-wrap:wrap;margin:20px 0}.controls{display:flex;gap:18px;flex-wrap:wrap;align-items:center}label{font-weight:600;cursor:pointer}input{accent-color:var(--accent)}button{background:white;border:1px solid #bbcbd2;color:var(--ink);padding:8px 14px;border-radius:6px;font:inherit;cursor:pointer}button:hover{background:#e9eff2}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}.entry{border:1px solid var(--line);border-radius:10px;background:var(--paper);overflow:hidden;min-width:0;display:flex;flex-direction:column}.entry-head{display:flex;gap:12px;align-items:flex-start;padding:16px 18px;min-height:83px}.num{font:600 13px/30px monospace;background:#eff3f6;border-radius:5px;min-width:34px;text-align:center}h2{margin:0;font-size:17px;line-height:1.4}.meta,.note{color:var(--muted);font-size:12px;margin:3px 0 0}.art{width:100%;aspect-ratio:4/3;display:grid;place-items:center;background:#e7ecf0;border-block:1px solid var(--line);overflow:hidden}.art img{width:100%;height:100%;display:block;object-fit:contain}.facts,.links{display:flex;flex-wrap:wrap;gap:8px 18px;padding:12px 18px;font-size:12px}.facts{color:var(--muted)}.note{margin:0 18px 10px}.links{border-top:1px solid var(--line);margin-top:auto}a{color:var(--accent);text-underline-offset:3px}a:focus-visible,button:focus-visible,input:focus-visible{outline:2px solid #137c88;outline-offset:3px}.blind-only{display:none}body.blind .reveal{display:none}body.blind .blind-only{display:block}footer{margin-top:24px;color:var(--muted);font-size:13px;border-top:1px solid var(--line);padding-top:14px}body.single .grid{grid-template-columns:minmax(0,1fr)}body.single .entry{max-width:950px;width:100%;margin:auto}@media(max-width:750px){main{padding:25px 14px}.grid{grid-template-columns:1fr}.toolbar{align-items:flex-start}.entry-head{min-height:auto}}
</style></head><body><main><header><div class="eyebrow">Single-task visual comparison · In progress</div><h1>Pelican SVG Benchmark</h1><p>One prompt. Highest available effort. Original SVG output from each system.</p><p class="notice">The organizer reports the same prompt and highest available effort. Labels and settings follow the submitted records; exact configurations are shown where known. No scores have been assigned.</p><div class="prompt"><span class="eyebrow">Shared prompt · 中文原文</span><p lang="zh-CN">__PROMPT__</p></div></header><div class="toolbar"><span>__COUNT__ artifacts · __INTERFACES__ · Native SVG rendering</span><div class="controls"><label><input id="blind" type="checkbox"> Hide model labels</label><label><input id="single" type="checkbox"> Single column</label><button id="restart" type="button">Restart animations</button></div></div><section class="grid" aria-label="SVG comparison">__CARDS__</section><footer>Original drawings preserved. Animation type is descriptive, not a quality score. Label hiding keeps the entry order fixed. <a href="prompt.md">Prompt record</a> · <a href="evaluation.md">Proposed rubric</a> · <a href="manifest.json">Run metadata</a></footer></main><script>
const blind=document.getElementById('blind'); const single=document.getElementById('single');
blind.addEventListener('change',()=>document.body.classList.toggle('blind',blind.checked));
single.addEventListener('change',()=>document.body.classList.toggle('single',single.checked));
let restartCount=0; document.getElementById('restart').addEventListener('click',()=>{restartCount++;document.querySelectorAll('.art img').forEach(img=>{let fresh=img.cloneNode();let url=new URL(img.getAttribute('src'),location.href);url.searchParams.set('restart',restartCount);fresh.src=url.href;img.replaceWith(fresh)})});
</script></body></html>'''
(ROOT/'index.html').write_text(page.replace('__COUNT__',str(len(cards))).replace('__INTERFACES__',esc(' · '.join(f'{sum(e.get("interface")==name for e in manifest["entries"])} {name}' for name in dict.fromkeys(e.get('interface') for e in manifest['entries']) if name))).replace('__CARDS__','\n'.join(cards)).replace('__PROMPT__',esc(prompt)),encoding='utf-8')
print(f'Built gallery for {len(cards)} entries; metadata written.')
