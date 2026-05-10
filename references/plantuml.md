# PlantUML authoring guide

## Rendering
Use `scripts/render_plantuml.py <input.puml>` — calls plantuml.com server with deflate+base64 encoding (no Java needed). It outputs SVG by default; flags add PNG/PDF.

```bash
run_python ~/.claude/skills/visualize2/scripts/render_plantuml.py outputs/login.puml \
    --formats svg,png,pdf --out outputs/login
```

## Sequence diagram
```plantuml
@startuml
title Login flow with 2FA
skinparam backgroundColor #ffffff
skinparam sequence {
  ArrowColor #1e1e1e
  ParticipantBorderColor #1e1e1e
  ParticipantBackgroundColor #f6f6f6
}

actor User
participant "Web App" as Web
participant "Auth Service" as Auth
database "User DB" as DB

User -> Web : email + password
Web -> Auth : POST /login
Auth -> DB : SELECT user
DB --> Auth : user record
alt password valid
    Auth --> Web : session token
else
    Auth --> Web : 401
end
@enduml
```

## Class diagram
```plantuml
@startuml
skinparam classAttributeIconSize 0
class Order {
  +id: UUID
  +placedAt: Date
  +total(): Money
}
class LineItem { +sku +qty +unitPrice }
class Customer { +id +email }
Customer "1" --> "*" Order
Order "1" *-- "1..*" LineItem
@enduml
```

## C4 Container
```plantuml
@startuml
!include <C4/C4_Container>
title Container — "Aurora"
Person(user, "Customer")
System_Boundary(s, "Aurora") {
  Container(spa, "SPA", "React")
  Container(api, "API", "Node.js")
  ContainerDb(db, "Postgres")
}
Rel(user, spa, "Uses", "HTTPS")
Rel(spa, api, "JSON")
Rel(api, db, "reads/writes")
@enduml
```
Note: `!include <C4/C4_Container>` works on plantuml.com.

## State diagram
```plantuml
@startuml
[*] --> Pending
Pending --> Paid : pay()
Paid    --> Shipped : ship()
Shipped --> [*]
Pending --> Cancelled : cancel()
@enduml
```

## Activity (modern syntax)
```plantuml
@startuml
start
:receive request;
if (cache hit?) then (yes)
  :return cached;
else (no)
  :query DB;
  :store in cache;
  :return fresh;
endif
stop
@enduml
```

## Use case
```plantuml
@startuml
left to right direction
actor Customer
actor Admin
rectangle "Order System" {
  Customer --> (Place Order)
  Customer --> (Track Order)
  Admin    --> (Refund)
}
@enduml
```

## ER (IE notation)
```plantuml
@startuml
entity Customer {
  *id : UUID
  --
  email : string
}
entity Order {
  *id : UUID
  --
  total : money
}
Customer ||--o{ Order
@enduml
```

## Gantt
```plantuml
@startgantt
Project starts 2026-01-01
[Design]   lasts 10 days
[Build]    lasts 20 days and starts at [Design]'s end
[Test]     lasts  5 days and starts at [Build]'s end
@endgantt
```

## Mindmap
```plantuml
@startmindmap
* visualize2
** methods
*** Plotly
*** PlantUML
*** Mermaid / D2
** outputs
*** SVG
*** PNG
*** PDF
@endmindmap
```

## Styling tips
- Use `skinparam` blocks at top for monochrome/branded look.
- For C4, prefer `!include <C4/C4_Context>` at L1, `_Container` at L2, `_Component` at L3.
- Keep titles brief; PlantUML's title rendering is fixed.
- For Japanese text: include `skinparam defaultFontName "Noto Sans CJK JP"` (server may or may not have it; PNG falls back gracefully).

## Quick syntax cheat-sheet
- `->` async, `-->` dashed, `->>` self-call
- `actor`, `boundary`, `control`, `entity`, `database`, `collections`, `queue`
- `note left/right of X : ...`, `note over A, B : ...`
- `==`, `..` for separators in sequences
