# Team Diagram

Agents do not talk to each other. All messages go through the travel agent.

```mermaid
flowchart TD
    S[Scenario] --> TA[travel-agent]
    TA <--> RC[rules-compliance]
    TA <--> B[budget]
    TA <--> L[logistics]
    TA <--> I[itinerary]
    TA --> OUT[trip_plan + trace]
    TA -. infeasible .-> H[Human: question + 2 alternatives]
```

## Order of work

```mermaid
flowchart TD
    A[1. rules-compliance: eligible destinations] --> C
    B[1. budget: destinations within budget, envelope] --> C
    C{Destination left?}
    C -- no --> INF[infeasible: ask human, build alternatives]
    C -- yes --> D[2. logistics: transport, hotel, rooms]
    D --> E[3. itinerary: activities]
    E --> F[4. budget: cost check]
    E --> G[4. rules-compliance: rule and consistency check]
    F --> R{Both approve?}
    G --> R
    R -- yes --> OK[feasible: build trip_plan]
    R -- no, round under 3 --> FIX[travel-agent returns veto to the proposer]
    FIX --> D
    R -- no, round 3 --> INF
```
