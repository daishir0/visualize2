# visualize2

> **Pick the best diagramming method for what you're trying to show, then ship the file.**
> A Claude Code Skill that dispatches to **6 visualization methods** and produces non-HTML artifacts (SVG / PNG / PDF / MP4 / GIF / JSON).

[![Skill format](https://img.shields.io/badge/Claude%20Code-Skill-7c5cff)](https://code.claude.com/docs/en/skills)
[![Output](https://img.shields.io/badge/output-SVG%20%7C%20PNG%20%7C%20PDF%20%7C%20MP4%20%7C%20GIF%20%7C%20JSON-2ee08a)](#-supported-methods)

---

## Why this skill?

The legacy `visualize` skill was Plotly-only and good at **data charts**.
But "visualize" really means many different things — sequence diagrams, architecture, animation, sketches, icons. Each has a *best* tool, and "Plotly + everything is HTML" is rarely it.

`visualize2` is a **dispatcher**. Tell it what you want; it picks the right method and produces a file you can drop into a slide / doc / repo / Slack.

> **Note.** HTML output is intentionally excluded. If you want HTML-first output (interactive dashboards, prototypes, landing pages), use the legacy `visualize` skill or `frontend-design` instead.

---

## Supported methods

| # | Method                          | Best for                                                                                | Output formats               |
|---|---------------------------------|------------------------------------------------------------------------------------------|------------------------------|
| 1 | **Plotly**                      | line / bar / scatter / histogram / box / pie / heatmap / radar / Sankey / treemap / sunburst / 3D / candlestick / funnel | SVG · PNG · PDF              |
| 2 | **PlantUML**                    | sequence / class / state / activity / use case / component / deployment / **C4** / ER / Gantt / mindmap | SVG · PNG · PDF              |
| 3 | **Mermaid**                     | flowchart / sequence / Gantt / ER / **userJourney** / **gitGraph** / **mindmap** / **timeline** / **quadrantChart** | SVG · PNG · PDF              |
| 4 | **D2**                          | architecture (beautiful default) / network / C4 / dataflow / hierarchical tree         | SVG · PNG · PDF              |
| 5 | **Excalidraw**                  | hand-drawn whiteboard sketches / brainstorming / informal architecture / discussion ER  | `.excalidraw` JSON (+ PNG/SVG export) |
| 6 | **svg-precision**               | icons / badges / minimalist logos / pixel-precise technical block diagrams              | SVG · PNG                    |
| 7 | **matplotlib animation / Manim** | algorithm / time-series / mathematical proof / packet-flow / step-by-step explainer    | MP4 · GIF                    |

A full **diagram-name → method** lookup table lives in [`references/methods.md`](references/methods.md).

---

## Two operating modes

### Interactive (default when intent is ambiguous)

Ask 1–3 short questions, then render:

```
You: 売上を可視化したい
Claude (visualize2): 何を見せたいですか？
                     1) 月次の推移（折れ線）
                     2) 地域比較（棒グラフ）
                     3) 構成比（円・ツリーマップ）
You: 1
Claude: Plotly + 折れ線 + SVG で作ります → outputs/revenue_trend.svg
```

### Automatic (no clarification when intent is fully specified)

```
You: ログインフローのシーケンス図をPDFで
Claude: PlantUML + シーケンス + PDF で生成します → outputs/login_sequence.pdf
```

Automatic mode kicks in when *type*, *content* and *output format* are all derivable from the request.

---

## Samples

A working sample for each method × output format lives under [`samples/`](samples/). Each subdirectory contains the source (where applicable) plus the rendered outputs in every supported format. Clone the repo and open the files locally to see exactly what each method produces.

| # | Method | Source | Outputs |
|---|---|---|---|
| 01 | **Plotly** | (script) | [`samples/01_plotly/revenue_dashboard.svg`](samples/01_plotly/revenue_dashboard.svg) · [`.png`](samples/01_plotly/revenue_dashboard.png) · [`.pdf`](samples/01_plotly/revenue_dashboard.pdf) |
| 02 | **PlantUML** | [`login_sequence.puml`](samples/02_plantuml/login_sequence.puml) | [`.svg`](samples/02_plantuml/login_sequence.svg) · [`.png`](samples/02_plantuml/login_sequence.png) · [`.pdf`](samples/02_plantuml/login_sequence.pdf) |
| 03 | **Mermaid** | [`onboarding_flow.mmd`](samples/03_mermaid/onboarding_flow.mmd) | [`.svg`](samples/03_mermaid/onboarding_flow.svg) · [`.png`](samples/03_mermaid/onboarding_flow.png) · [`.pdf`](samples/03_mermaid/onboarding_flow.pdf) |
| 04 | **D2** | [`architecture.d2`](samples/04_d2/architecture.d2) | [`.svg`](samples/04_d2/architecture.svg) · [`.png`](samples/04_d2/architecture.png) · [`.pdf`](samples/04_d2/architecture.pdf) |
| 05 | **Excalidraw** | — | [`architecture.excalidraw`](samples/05_excalidraw/architecture.excalidraw) (open at https://excalidraw.com → File → Open; export PNG/SVG from there) |
| 06 | **svg-precision** | [`spec.json`](samples/06_svg_precision/spec.json) | [`data_pipeline.svg`](samples/06_svg_precision/data_pipeline.svg) · [`.png`](samples/06_svg_precision/data_pipeline.png) |
| 07 | **matplotlib animation** | (script) | [`data_flow.mp4`](samples/07_animation/data_flow.mp4) · [`data_flow.gif`](samples/07_animation/data_flow.gif) |

**What each sample shows**
- **01 Plotly** — a revenue dashboard combining a line chart (monthly revenue) and a bar chart (MoM growth) as 2 stacked subplots with brand colors.
- **02 PlantUML** — login sequence diagram with `alt` branch (password valid / invalid), 4 actors (User / Web / Auth / DB / TOTP).
- **03 Mermaid** — left-to-right onboarding flowchart with branching (`new user?`, `first action?`) and a join back to the daily-use loop.
- **04 D2** — Aurora service architecture: client → CDN → WAF → SPA → API → Postgres / Redis / Worker → S3, with `cylinder` and `cloud` shapes.
- **05 Excalidraw** — hand-drawn-style architecture sketch (Web Client → API Gateway → Auth Svc + Postgres) editable on excalidraw.com.
- **06 svg-precision** — minimalist data pipeline (Source → Transform → Sink) authored from a spec.json scene graph, 4px grid, gradient on the middle node.
- **07 animation** — 4-stage pipeline (Ingest → Validate → Enrich → Store) with a packet animating through it, ease-in-out interpolation, MP4 (1200×480, 30fps) and GIF.

> **Tip.** GitHub renders SVG / PNG / PDF previews in-browser (click the file). For MP4/GIF, GitHub plays them inline. For Excalidraw JSON, copy the raw content into excalidraw.com.

---

## Installation

This is a **Claude Code Skill** — it runs inside Claude Code (or any agent that reads `~/.claude/skills/`).

```bash
# 1. Clone into your skills directory
git clone https://github.com/daishir0/visualize2 ~/.claude/skills/visualize2

# 2. Install Python dependencies (one-time)
pip install plotly kaleido cairosvg matplotlib pillow
#   (Optional, only if you'll use animation MP4)
#   sudo apt install ffmpeg          # Linux
#   brew install ffmpeg               # macOS

# 3. (Optional) install local renderers for fully-offline use
#   D2 (recommended — Kroki D2 endpoint is unreliable in some environments)
curl -fsSL https://d2lang.com/install.sh | sh -s --
#   Mermaid CLI
npm install -g @mermaid-js/mermaid-cli
#   PlantUML jar
curl -L -o ~/plantuml.jar https://github.com/plantuml/plantuml/releases/latest/download/plantuml.jar
```

Skill auto-detects local binaries (`d2`, `mmdc`) and uses them when present; otherwise falls back to public services (`plantuml.com`, `mermaid.ink`, `kroki.io`).

---

## Usage

Once installed, just ask Claude:

```
グラフ化して
シーケンス図を書いて
アーキテクチャ図をD2でPDF出力
ピタゴラスの定理をGIFアニメに
ER図をMermaidで
ヒートマップをSVGで
```

The skill picks the method, generates the file, and reports the path.

### Calling scripts directly

The bundled scripts can be invoked outside Claude as well:

```bash
# PlantUML  (.puml → .svg / .png / .pdf)
python ~/.claude/skills/visualize2/scripts/render_plantuml.py mydiagram.puml --formats svg,png,pdf

# Mermaid   (.mmd → .svg / .png / .pdf)
python ~/.claude/skills/visualize2/scripts/render_mermaid.py myflow.mmd --formats svg,png,pdf

# D2        (.d2 → .svg / .png / .pdf)
python ~/.claude/skills/visualize2/scripts/render_d2.py myarch.d2 --formats svg,png,pdf

# SVG → PDF or PNG
python ~/.claude/skills/visualize2/scripts/svg_to_pdf.py icon.svg icon.pdf
python ~/.claude/skills/visualize2/scripts/svg_to_pdf.py icon.svg icon.png --scale 2
```

> **Note about `run_python`.** Some examples in `SKILL.md` and `references/*.md` use a `run_python` helper (e.g. `run_python ~/.claude/skills/visualize2/scripts/render_plantuml.py …`). This is a personal Python wrapper defined in the author's `~/.claude/CLAUDE.md` (it sources `~/.claude/lib/load_env.sh` and dispatches to a configured Python interpreter such as a conda env). **It is not part of this skill.** If you don't have it, simply replace `run_python` with `python` (or `python3`, or whatever Python entry point has the required packages installed). The skill's scripts work with any standard Python 3.8+.

---

## Repository layout

```
visualize2/
├── SKILL.md                 # the skill itself (frontmatter + body)
├── README.md                # this file (GitHub-only, ignored at runtime)
├── references/              # progressively-loaded per-method guides
│   ├── methods.md           # diagram-name → method lookup table
│   ├── plotly.md            # Plotly recipes, palettes, Japanese fonts
│   ├── plantuml.md          # UML / C4 templates, styling
│   ├── mermaid_d2.md        # Mermaid + D2 syntax
│   ├── excalidraw.md        # .excalidraw JSON v2 schema
│   ├── svg_precision.md     # SVG spec rules (4px grid, hairlines)
│   └── animation.md         # matplotlib / Manim animation patterns
├── scripts/
│   ├── render_plantuml.py   # plantuml.com server (no Java needed)
│   ├── render_mermaid.py    # mermaid.ink → Kroki fallback → mmdc
│   ├── render_d2.py         # local d2 → Kroki fallback
│   └── svg_to_pdf.py        # cairosvg helper
└── samples/                 # one rendered sample per method × format
    ├── 01_plotly/           # SVG / PNG / PDF
    ├── 02_plantuml/         # .puml + SVG / PNG / PDF
    ├── 03_mermaid/          # .mmd  + SVG / PNG / PDF
    ├── 04_d2/               # .d2   + SVG / PNG / PDF
    ├── 05_excalidraw/       # .excalidraw JSON
    ├── 06_svg_precision/    # spec.json + SVG / PNG
    └── 07_animation/        # MP4 / GIF
```

---

## How method selection works

The skill applies these rules **top-to-bottom** (first match wins):

1. **User explicitly named a method** ("PlantUMLで", "Mermaidで", "D2で", …) → use it.
2. **Animation / motion / GIF / MP4** → matplotlib animation.
3. **UML/C4-named diagram** (sequence / class / state / activity / component / use case / deployment / C4) → **PlantUML**.
   - exception: `flowchart` → Mermaid; **C4 with prettiest defaults** → D2.
4. **Mermaid-native chart** (gitGraph / mindmap / timeline / quadrantChart / userJourney / requirementDiagram) → **Mermaid**.
5. **Architecture / system / network / dataflow** with no DSL preference → **D2**.
6. **Whiteboard / sketch / brainstorm** → **Excalidraw**.
7. **Icon / badge / logo / precise SVG** → **svg-precision**.
8. **Numeric data → chart** → **Plotly** (line/bar/etc. by data shape).
9. **Tie-breaker**: PlantUML > D2 > Mermaid > Plotly > Excalidraw > svg-precision > animation.

See [`SKILL.md`](SKILL.md) §3 for the full ruleset and [`references/methods.md`](references/methods.md) for the diagram-name index.

---

## Output format defaults

| Method                 | Default | Also supported |
|------------------------|---------|----------------|
| Plotly                 | SVG     | PNG, PDF       |
| PlantUML               | SVG     | PNG, PDF       |
| Mermaid                | SVG     | PNG, PDF       |
| D2                     | SVG     | PNG, PDF       |
| Excalidraw             | `.excalidraw` (JSON) | PNG, SVG (export) |
| svg-precision          | SVG     | PNG            |
| matplotlib animation   | MP4     | GIF            |

Files land in `./outputs/` (relative to project CWD) unless you specify a path.

---

## Dependencies

| Method | Required | Optional (faster/offline) |
|---|---|---|
| Plotly       | `plotly`, `kaleido`           |   |
| PlantUML     | network access to `plantuml.com` | `java` + `plantuml.jar` |
| Mermaid      | network to `mermaid.ink` or `kroki.io` | `mmdc` (`@mermaid-js/mermaid-cli`) |
| D2           | network to `kroki.io` *(unreliable)* | **`d2` binary (recommended)** |
| Excalidraw   | none (writes JSON only)       | Playwright for self-render |
| svg-precision| `cairosvg`                    |   |
| Animation    | `matplotlib`, `Pillow` (GIF)  | `ffmpeg` for MP4 |

---

## Development

```bash
# Validate the skill structure (uses skill-creator's validator)
python ~/.claude/skills/skill-creator/scripts/quick_validate.py ~/.claude/skills/visualize2

# Package as a redistributable .skill file
python ~/.claude/skills/skill-creator/scripts/package_skill.py ~/.claude/skills/visualize2 ./dist
```

---

## Roadmap

- [ ] First-class Manim path (currently delegates to matplotlib unless explicitly requested)
- [ ] Excalidraw self-render via Playwright (auto-export PNG/SVG without manual step)
- [ ] D2 layout-engine selection (`tala` when available)
- [ ] Local Mermaid + Puppeteer fallback that survives without `mmdc`
- [ ] Brand-color auto-pickup (read theme tokens from a project file)

---

## License

MIT — see [`LICENSE`](LICENSE).

---

## Acknowledgements

Built on the shoulders of:
[Plotly](https://plotly.com/), [PlantUML](https://plantuml.com/), [Mermaid](https://mermaid.js.org/),
[D2 (Terrastruct)](https://d2lang.com/), [Excalidraw](https://excalidraw.com/),
[Manim](https://www.manim.community/), [matplotlib](https://matplotlib.org/),
[Kroki](https://kroki.io/), [mermaid.ink](https://mermaid.ink/), [cairosvg](https://cairosvg.org/).
