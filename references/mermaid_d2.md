# Mermaid + D2 authoring guide

Two text-DSL methods that render to SVG/PNG/PDF.
- **Mermaid**: huge ecosystem support (GitHub, Notion, Zenn) — diagrams *embed* easily as text.
- **D2**: highest default visual quality for architecture/network/C4.

## Rendering
```bash
run_python ~/.claude/skills/visualize2/scripts/render_mermaid.py outputs/flow.mmd --formats svg,png,pdf
run_python ~/.claude/skills/visualize2/scripts/render_d2.py       outputs/arch.d2  --formats svg,png,pdf
```
Both scripts call Kroki by default; if local `mmdc` / `d2` binaries are present they will be preferred (faster, offline).

## Mermaid — flowchart (most common)
```mermaid
flowchart LR
  A[User] --> B{Logged in?}
  B -- yes --> C[Dashboard]
  B -- no  --> D[Login]
  D --> C
```

## Mermaid — sequence
```mermaid
sequenceDiagram
  actor U as User
  participant API
  participant DB
  U->>API: GET /me
  API->>DB: SELECT user
  DB-->>API: row
  API-->>U: 200 JSON
```

## Mermaid — Gantt
```mermaid
gantt
  title 2026 Q2 plan
  dateFormat  YYYY-MM-DD
  section Design
  research        :a1, 2026-04-01, 7d
  wireframes      :a2, after a1,  10d
  section Build
  api             :b1, 2026-04-15, 14d
  ui              :b2, after b1,  10d
```

## Mermaid — ER
```mermaid
erDiagram
  CUSTOMER ||--o{ ORDER : places
  ORDER    ||--|{ LINE_ITEM : contains
  PRODUCT  ||--|{ LINE_ITEM : "appears in"
```

## Mermaid — userJourney
```mermaid
journey
  title Onboarding journey
  section Signup
    Visit landing : 4 : Visitor
    Create account: 3 : User
  section Activate
    First action  : 5 : User
    Daily use     : 4 : User
```

## Mermaid — quadrantChart
```mermaid
quadrantChart
  title Reach vs Cost
  x-axis Low Reach --> High Reach
  y-axis Low Cost  --> High Cost
  quadrant-1 Premium
  quadrant-2 Aspirational
  quadrant-3 Avoid
  quadrant-4 Cheap & cheerful
  Campaign A: [0.3, 0.6]
  Campaign B: [0.7, 0.4]
```

## Mermaid — timeline
```mermaid
timeline
  title visualize2 history
  2026-05 : Skill scaffolded
        : First reference set
  2026-06 : First production run
```

## Mermaid — gitGraph, mindmap, pie, sankey-beta, requirementDiagram, stateDiagram-v2
Mermaid-native types — see https://mermaid.js.org for the latest specs (Mermaid evolves quickly).

## D2 — architecture
```d2
title: Service architecture { shape: text; near: top-center; style.font-size: 24 }

Client.User: User Browser
Edge: { CDN; WAF }
App: {
  SPA: "Web SPA\nReact"
  API: "API\nNode.js"
  Worker: "Worker\nPython"
}
Data: {
  Postgres: { shape: cylinder }
  Redis:    { shape: cylinder }
  S3:       { shape: cloud }
}
Client.User -> Edge.CDN -> Edge.WAF -> App.SPA
App.SPA   -> App.API: "JSON / GraphQL"
App.API   -> Data.Postgres
App.API   -> App.Worker
App.Worker -> Data.S3
```

## D2 — C4 (cleaner than PlantUML's default)
```d2
classes: {
  person:    { shape: person; style.fill: "#08427b"; style.font-color: white }
  ext:       { shape: rectangle; style.fill: "#999"; style.font-color: white }
  container: { shape: rectangle; style.fill: "#1168bd"; style.font-color: white }
  db:        { shape: cylinder;  style.fill: "#1168bd"; style.font-color: white }
}

user.class: person
user: "Customer"

aurora: {
  spa.class: container
  spa: "SPA\n[React]"
  api.class: container
  api: "API\n[Node.js]"
  db.class: db
  db: "Postgres"
}

stripe.class: ext
stripe: "Stripe"

user -> aurora.spa: "Uses"
aurora.spa -> aurora.api: "JSON"
aurora.api -> aurora.db
aurora.api -> stripe: "charges"
```

## D2 — layout engines
- `dagre` (default) — fast, basic
- `elk` — better for complex graphs (`d2 --layout=elk`)
- `tala` — Terrastruct's commercial engine, best aesthetics

## Picking between Mermaid and D2
| Need | Pick |
|---|---|
| GitHub README / Notion native | Mermaid |
| flowchart, gantt, journey, gitGraph | Mermaid |
| beautiful architecture/network out of the box | D2 |
| C4 with maximum polish | D2 |
| ER, sequence, state | Either; Mermaid for ergonomics |

## Pitfalls
- Mermaid: complex flowcharts can collapse — split into subgraphs.
- D2: requires `d2` binary or Kroki; not natively rendered by GitHub.
- Both: indent carefully — DSL parsers are picky.
