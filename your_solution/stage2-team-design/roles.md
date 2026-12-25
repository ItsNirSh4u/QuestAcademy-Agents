# Team Design: Roles

Five agents: the travel agent and four specialists. Specialists propose or check; they never talk to each other. Every message goes through the travel agent and is logged in the trace.

| Name | Role | Input | Output | Tools / data | Guardrails | Veto | Why it exists (stage 1 failure) |
|---|---|---|---|---|---|---|---|
| travel-agent | Runs the team, routes proposals and vetoes, decides when to stop, and builds the final plan and trace | Scenario | `trip_plan` and `trace` JSON | Calls the other four agents; reads the scenario | No invented items, prices or constraints; no skipping a veto; at most 3 revision rounds; never returns `feasible` without Budget and Rules & Compliance approval | Final decision | No process, no trace, no fixed decision order (failures 1 and 3) |
| logistics | Proposes destination, transport, hotel and room split | Scenario, eligible destinations, budget envelope, `transport.json`, `hotels.json` | Destination, `transport`, `lodging`, `tradeoffs` for its choices | Filtered transport and hotel data | Only ids from the data; no activities; no budget changes; no passport decisions | No | One agent chose everything in one pass with no fixed order (failure 3) |
| itinerary | Proposes activities per day and per traveler | Scenario, chosen destination, transport times, lodging, remaining budget, `activities.json` | `days`, `tradeoffs` for its choices | Filtered activity data | Only ids from the data; no transport or hotel changes; every activity inside opening hours and at least its duration | No | Wishes and activity conflicts handled implicitly with no record (failures 2 and 3) |
| budget | Sets the budget envelope before booking and approves or rejects each proposal on cost | Scenario budgets, proposed ids, `rules.json` | Envelope per destination and category; approve, or veto with a concrete cut | Cost calculator tool using the cost rules in `rules.json` | Does not choose items; cuts must reference existing ids; does not relax the budget | Yes: group budget exceeded, personal cap exceeded (including room share) | Total depended on the run (failure 3) |
| rules-compliance | Checks every hard rule and that the explanations match the plan | Scenario, proposals, `rules.json`, all data | Eligible destinations; approve, or veto with the violated rule | Rule checker tool | Does not propose items; does not relax a rule | Yes: passport, required documents, `abroad_only`, service days, transfer and buffer times, opening hours, steps, dietary, overlaps, bed per night, tradeoffs contradicting the plan, unknown ids | No independent check, tradeoff contradicting the plan (failures 1 and 2) |

## Why this team and not a smaller one?

- Proposers and checkers are separate because an agent that grades its own work missed its own errors in stage 1.
- Logistics and itinerary are separate because transport and lodging fix the arrival and departure times and the budget left, and activities depend on them.
- Budget is its own agent because it cuts across every proposal and sets the envelope before booking.
- Rules and compliance is one agent because passports, documents, hours, steps, diet and consistency are all pass/fail checks against the data with the same veto authority.
- There is no separate accessibility, dietary or documents agent: each is a single filter inside a rule checker or a proposer.
- There is no assembler agent: the travel agent builds the final output.
- There is no researcher agent: the data fits in a prompt and is filtered by code.
