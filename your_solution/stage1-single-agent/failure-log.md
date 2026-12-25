# Failure Log

Single agent, claude-sonnet-5-5, scenarios s2 and s3, two runs each (`runs/run1`, `runs/run2`). All four plans passed the validator's fact checks (budget, passports, steps, opening hours, ids).

## Failure 1: No trace, no review step
- **Scenario:** s2 and s3, both runs
- **What happened:** The agent returned only a plan. There is no log of decisions, no second agent checking the plan, and no vetoes or revision rounds.
- **Quote from output:**
  > ✗ trace: חסר הקובץ trace_s2.json
  > ✗ trace: חסר הקובץ trace_s3.json
- **Why it is a failure:** The required output includes a trace with several agents and rounds. A single agent produces no audit trail, so nothing can be checked or corrected before the plan is returned.

## Failure 2: Tradeoff contradicts the plan
- **Scenario:** s3, run1
- **What happened:** The agent states that Ran skips the spa and snorkeling, but the plan books Ran for both.
- **Quote from output:**
  > "רן משתתף בפחות פעילויות בתשלום. אין לו שייט ביום הראשון וגם לא ספא ושנורקלינג בימים האחרים"
  
  Plan, 2027-03-23: `A-ETH-08` (spa) with `["itai", "ran", "yael"]`. Plan, 2027-03-25: `A-ETH-01` (snorkeling) with `["noa", "dana", "itai", "ran", "yael"]`.
- **Why it is a failure:** The explanation is false with respect to the plan. The validator checks facts, not explanations, so nothing catches it.

## Failure 3: Inconsistent decisions between runs and missing rationale
- **Scenario:** s2 and s3, run1 vs run2
- **What happened:** The same input gave different transport and totals, and run2 s2 dropped the tradeoff that records why Yael's passport rules out Athens.
- **Quote from output:**
  > s2 run1: `"transport_id": "T-ETH-B1"`, `"total": 16605`; s2 run2: `"transport_id": "T-ETH-F1"`, `"total": 16715`
  > s3 run1: `"total": 18850`; s3 run2: `"total": 20370`
  > s2 run1: "הדרכון של יעל פג ב-20.5.2027, פחות מ-3 חודשים אחרי החזרה, ולכן אתונה (שנגן) לא מתאימה"; s2 run2: no tradeoff mentions Yael or the passport.
- **Why it is a failure:** The plan depends on the run. Nothing fixes the order of decisions (destination and passport first, then transport, then budget) or enforces that every constraint-driven choice is recorded.

## What we learned
Fact errors did not appear in these scenarios; the weaknesses are process ones: no independent check of the plan, no check of explanations against the plan, and no fixed order of decisions. This leads to separate roles for logistics and constraints, itinerary, budget, and a reviewer that checks the final plan against the tradeoffs, coordinated by an orchestrator that writes the trace.
