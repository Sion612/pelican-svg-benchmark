# Pelican SVG Benchmark

**One prompt. Highest available effort. Raw SVG outputs.**

A side-by-side comparison of AI systems producing an SVG of a pelican riding a bicycle. This repository contains **eight submitted artifacts — four from Antigravity and four from Codex**, their original SVG code, and a gallery. The comparison is in progress; scores have not been assigned.

## The prompt

The organizer confirmed this exact Chinese prompt for all eight submissions:

```text
请生成一个 SVG：一只鹈鹕正在骑自行车。直接输出完整可运行的 SVG 代码
```

The prompt asks for a complete, runnable SVG of a pelican riding a bicycle. It does not require animation, a background, particular dimensions, or a particular artistic style. [`prompt.md`](prompt.md) preserves the test input verbatim.

## Gallery

Open [`index.html`](index.html) locally in a browser, or host the static folder with GitHub Pages. The gallery preserves each artwork's aspect ratio within a common display area. It supports two columns, a single column, hiding model labels, restarting animations, and downloading the original SVGs. Both SVG animation elements (SMIL) and CSS animations are retained.

The label-hiding control keeps the existing entry order. It is a presentation aid, not a randomized or secure blind judging system. Entry numbers record collection order, not quality or ranking.

| Entry | Interface / harness | Reported model / configuration | SVG | Original response |
|:--|:--|:--|:--|:--|
| 01 | Antigravity | Orchestrator Neon (xhigh) | [SVG](outputs/01.svg) | [Text](raw/01.txt) |
| 02 | Antigravity | Neon (xhigh) | [SVG](outputs/02.svg) | [Text](raw/02.txt) |
| 03 | Antigravity | Orchestrator Carbon High | [SVG](outputs/03.svg) | [Text](raw/03.txt) |
| 04 | Antigravity | Orchestrator Opus (High) | [SVG](outputs/04.svg) | Pasted SVG only |
| 05 | Codex | OpenAI 6.2 Astra (Max) | [SVG](outputs/05.svg) | Original SVG from ZIP |
| 06 | Codex | OpenAI 6.2 Sol (Max) | [SVG](outputs/06.svg) | Original SVG from ZIP |
| 07 | Codex | OpenAI 6.1 Sol (Max) | [SVG](outputs/07.svg) | Original SVG from ZIP |
| 08 | Codex | OpenAI 6 Astra (Max) | [SVG](outputs/08.svg) | Original SVG from ZIP |

Model labels follow the organizer's descriptions and the uploaded filenames. The earlier draft's expanded label for entry 02 has been corrected to the supplied **Neon (xhigh)**; its provider and exact version are not established by the supplied material. Entry 01 is attributed to **Orchestrator Neon (xhigh)**, distinct from entry 02, **Neon (xhigh)**. Entry 04 is attributed to **Orchestrator Opus (High)**. No official model IDs or additional versions have been inferred.

### Run settings and animation

| Entry | Interface / harness | Exact effort label supplied | Animation in submitted code |
|:--|:--|:--|:--|
| 01 | Antigravity | xhigh | No animation detected |
| 02 | Antigravity | xhigh | No animation detected |
| 03 | Antigravity | High | SMIL: 11 elements |
| 04 | Antigravity | High | SMIL: 6 elements |
| 05 | Codex | Max | CSS: 1 keyframes definition |
| 06 | Codex | Max | No animation detected |
| 07 | Codex | Max | No animation detected |
| 08 | Codex | Max | No animation detected |

Antigravity is the interface for entries 01–04; Codex is the interface for entries 05–08. Orchestrator is a configuration label within the Antigravity group. The organizer reports using the **highest available setting for every run**. The exact effort labels are confirmed by the organizer for all eight entries: xhigh for 01–02, High for 03–04, and Max for 05–08. “Highest available” does not establish equal compute, latency, or cost across systems.

SMIL element counts and CSS keyframes counts describe different source-code constructs and must not be compared as amounts of animation or quality scores. Entry 05 has CSS animation despite having zero SMIL elements; it also includes a reduced-motion preference rule.

## Reproducibility

- **Prompt:** [`prompt.md`](prompt.md). The exact text and its use across all eight submissions were confirmed by the organizer. Independent session logs for every run were not supplied.
- **Configuration:** [`manifest.json`](manifest.json) records the model label, interface/harness and effort separately. Labels are as reported by the organizer, not independently verified model identifiers. Exact versions, dates/times and durations should be added when available.
- **Preservation:** entries 01–03 are the SVG blocks previously extracted from their supplied responses; entry 04 is the pasted SVG. Entries 01–04 are unchanged from the previous repository archive. Entries 05–08 are byte-for-byte copies of the SVGs in the new ZIP, assigned in its original entry order. The drawings and animation instructions are not altered.
- **Provenance:** [`manifest.json`](manifest.json) retains the original filenames and source hashes for entries 05–08. [`artifact-metadata.json`](artifact-metadata.json) records byte counts, dimensions, animation mechanisms, and SHA-256 hashes for all eight. Only entries 01–03 include separate original response text; the other entries are not represented as complete conversation transcripts.
- **Scope:** Eight configurations in two interfaces, split evenly between Antigravity (01–04) and Codex (05–08). Since models also vary, this comparison cannot isolate the causal effect of the interface.
- **Status:** no rankings or numerical scores have been assigned. This is a one-task comparison, not a general intelligence or coding benchmark.

## Proposed protocol for future runs

1. Use an identical prompt in a clean conversation or session. Save the exact prompt and unedited output, and record the model name/version, interface, effort, tools allowed, and elapsed time when available.
2. Prefer the first completed output per configuration. If an entry uses retries, human edits, a multi-agent orchestrator or automatic preview/fix loops, disclose that separately. Do not silently select the best of several runs. The selection procedure for existing runs is not yet confirmed.
3. If the output is invalid, retain it as a result. Do not repair it for the official comparison. A corrected version may be supplied separately, clearly labelled.
4. Evaluate the same display area and use the same rubric; score blind before revealing labels. Report scores and disagreements rather than silently revising the rubric after seeing results.
5. Compare highest-available-effort systems as configured; this does not imply equal token budgets, costs or latency. For stronger evidence, repeat across multiple independent runs.

See [`evaluation.md`](evaluation.md) for the proposed rubric (not yet applied).

## Add an entry

Save the original answer in `raw/NN.txt` when it is available, copy or extract the unchanged SVG into `outputs/NN.svg`, and append an entry to `manifest.json`. Use `raw_response: null` if only an SVG was supplied; record its original filename instead. Then run:

```sh
python scripts/build.py
```

The build checks XML validity, duplicate IDs, internal references and common active/external content, then regenerates the gallery and artifact metadata. It distinguishes SMIL elements from CSS animation declarations. These source checks are not a universal sanitizer or a substitute for rendered inspection. The build uses only Python's standard library.

## Publish with GitHub Pages

The contents of this folder are ready to place at a repository root. The generated `index.html` needs no server-side code or package installation, and `.nojekyll` is included. Publishing the repository and enabling hosting are separate actions; generating this archive does not publish it.

## 中文说明

本项目对比相同提示词下各 AI 系统生成“骑自行车的鹈鹕”SVG 的效果。当前共收录八份作品，Antigravity 与 Codex 各四份。统一提示词已由组织者确认，01–04 为 Antigravity（01 为 Orchestrator Neon xhigh，02 为 Neon xhigh，04 为 Orchestrator Opus High），05–08 为 Codex，按原压缩包顺序编号。原始 SVG 内容不变；原始回答文本仅在实际提供时收录。

所有作品均按组织者的说明记录为使用当时可选的最高档位；具体档位均已确认：01–02 为 xhigh，03–04 为 High（04 的最高档位），05–08 均为 Max。模型与运行环境分开登记；Orchestrator 为 Antigravity 组内配置标注。由于底层模型也不同，本横评不能单独确定运行环境的因果影响。

网页支持两栏对比、单列查看、隐藏模型标签、重播动画及下载 SVG。隐藏标签不会打乱顺序，不等于严格随机盲评。03、04 使用 SVG 动画元素，05 使用 CSS 动画。原提示词未要求动画，因此动画不自动加分。评分方法见 `evaluation.md`，尚未打分。

No license has been selected yet; select appropriate terms before public distribution.
