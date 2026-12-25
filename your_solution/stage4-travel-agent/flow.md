# Flow

```mermaid
flowchart TD
    S[Scenario] --> TA[travel-agent]
    TA --> G{Gate: rules-compliance + budget}
    G -- no destination --> INF
    G -- destination left --> D[Choose destination, budget envelope]
    D --> L[logistics proposes]
    L --> I[itinerary proposes]
    I --> C{budget + rules-compliance check}
    C -- both approve --> OK[Assemble feasible trip_plan + trace]
    C -- veto, round under 3 --> R[Violation returned to owner]
    R --> L
    C -- veto, round 3 --> INF[Infeasible]
    INF --> A[Build 2 alternatives with relaxes]
    A --> H[trip_plan infeasible + question_for_human + trace with escalate]
```
