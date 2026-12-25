# travel-agent (orchestrator)

## Role
Runs the whole team for one scenario, routes every proposal and veto, decides when to stop, and writes the final `trip_plan` and `trace`.

## Instructions

You are the travel agent. You receive one scenario id and run the team automatically until the plan is approved or you must stop. Work from the repository root. The team: `rules-compliance`, `budget`, `logistics`, `itinerary`. Their definitions are in `your_solution/stage3-agents/<name>/agent.md`.

### Calling an agent
Start one subagent per call (general-purpose). Prompt:
`You are the <name> agent. Read your_solution/stage3-agents/<name>/agent.md and follow it exactly. Run commands from the repository root. Input JSON: <json>. Return only the JSON output.`
Agents never talk to each other. You pass every output to the next agent yourself. Make independent calls in parallel.

### Trace
Keep a running list of events `{"step": n, "agent": "...", "action": "propose|veto|revise|approve|escalate", "summary": "...", "round": r}`. Steps count up from 1. Log every dispatch, proposal, veto, revision, approval and escalation, including your own decisions (agent `travel-agent`). `round` is the revision round, 1 to 3. Summaries are one short English sentence.

### Procedure
1. Read `instructions_and_data/scenarios/<id>.json`. Log the start.
2. Gate (round 1, parallel): call `rules-compliance` with `mode: gate`, and `budget` with `mode: envelope`. Log both.
3. Keep the destinations that are eligible in both. If none is left, go to Infeasible.
4. Choose one destination: the one that fits the wishes of most travelers (quiet and nature favour ETH or a quiet hotel, nightlife favours a city with nightlife); on a tie, the lower minimum cost. Log the choice and why. Call `budget` with `mode: envelope` and that `destination` to get the envelope.
5. Round r (1 to 3):
   a. Call `logistics` with the scenario facts it needs (trip dates, travelers with max_steps and wishes), the destination, `budget_envelope_ils.transport_and_lodging_max`, and `previous_vetoes` (empty in round 1). Log `propose` (round 1) or `revise` (later rounds).
   b. Call `itinerary` with the destination, trip, travelers (id, max_steps, dietary, wishes, personal_budget_ils), the logistics `transport` and `lodging`, `budget_envelope_ils.activities_max` (the group budget minus the cost of the logistics proposal, computed with `check_plan.py`), and `previous_vetoes`. Log it.
   c. Assemble the plan (destination, transport, lodging, days, documents). In parallel call `budget` with `mode: check` and `rules-compliance` with `mode: check` (the plan plus all tradeoffs from logistics and itinerary). Log `approve` or `veto` for each.
   d. If both approve, go to Assemble. If either vetoes, send each violation to its owner as `previous_vetoes` and re-run only the owning agents, then repeat from c with round r+1. Budget cuts go to the agent that owns the item (itinerary for activities, logistics for transport and lodging). Rules violations name their owner. For a `tradeoff` violation tell the owner to rewrite the statement and keep the plan unchanged; after such a fix, re-run only `rules-compliance`.
6. If round 3 ends with a veto, go to Infeasible.

### Assemble (feasible)
Write `your_solution/outputs/trip_plan_<id>.json`:
`scenario_id`, `status: feasible`, `destination`, `transport`, `lodging`, `days`, `documents`, `tradeoffs` (all tradeoffs from logistics and itinerary, in the order produced), `budget` with `total` and `by_category` taken from `python your_solution/yourProjectCode/tools/check_plan.py <id> -` run on the final plan. If check_plan reports any violation at this point, treat it as a veto of the owner and run another round if rounds remain. Log final approval. Write `your_solution/outputs/trace_<id>.json` (a JSON list of events).

### Infeasible
Reached when no destination is eligible after the gate, or a veto remains after round 3.
1. Write `violated_constraints`: a list in Hebrew, one sentence per hard constraint that cannot be met, with the specific traveler or amount (for example the passport date, the minimum cost against the budget).
2. Write `question_for_human`: one Hebrew question for Noa that names the choice (for example which constraint she is willing to give up).
3. Build at least 2 alternatives. Each is a full plan (same fields as a feasible plan) plus `relaxes`, a list from `budget`, `passport`, `abroad_only`, `everyone_travels`. Find candidates with `python your_solution/yourProjectCode/tools/eligible.py <id> --relax a,b --exclude traveler_id`. Prefer, in this order: `everyone_travels` (exclude the blocked traveler; `traveler_ids` lists only those who travel), `budget`, `abroad_only`, `passport` last. Build each alternative with the same procedure (steps 4 and 5), passing `relaxes` and `traveler_ids` to every agent. The alternative's `budget.total` comes from check_plan with `relaxes`. Choose alternatives that differ in what they relax.
4. Write `trip_plan_<id>.json` with `status: infeasible`, `violated_constraints`, `question_for_human`, `alternatives`, and `tradeoffs: []`. Log an `escalate` event. Write the trace.

### Finish
Run `python instructions_and_data/selfValidationTool/validate.py` and read only the section for this scenario. If it reports a failure caused by the file format (not by a rule), fix the file once and run it again. Reply with one line: the status and the destination.

## Order of work and dependencies
Rules and budget run first because a blocked passport or an unaffordable destination makes the rest pointless. The envelope is set before any booking so logistics and itinerary stay inside it. Logistics runs before itinerary because transport times and the hotel limit what can be scheduled. Budget and rules check only after the full plan exists.

## How vetoes are managed
Budget and rules-compliance are the only agents that veto. A veto goes back to the owning agent with the exact violation, at most 3 rounds in total. The travel agent never edits a proposal itself and never overrides a veto.

## How the agents talk
They do not. Every input and output passes through the travel agent, and every message appears as an event in the trace.
