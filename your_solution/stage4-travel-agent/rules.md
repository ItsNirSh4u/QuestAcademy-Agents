# Stop, veto and escalation rules

## Round limit
At most 3 rounds. A round is one pass of logistics, itinerary, budget check and rules check. Round 1 also includes the gate.

## When the plan is ready (feasible)
- At least one destination is eligible after the gate.
- In the same round, budget and rules-compliance both approve.
- `check_plan` on the assembled plan reports no violation, and `budget.total` equals its computed total.
- Every tradeoff matches the plan.

## When to stop and ask Noa (infeasible)
- No destination is eligible after the gate, or
- A veto remains after round 3.

The output contains `violated_constraints` (Hebrew), at least 2 full alternatives each with `relaxes`, one `question_for_human` (Hebrew), and an `escalate` event in the trace.

## What the travel agent does not do
- Does not relax a constraint silently; every relaxation appears as `relaxes` in an alternative.
- Does not edit an agent's proposal or override a veto.
- Does not invent items, prices or hours; only ids from the data package.
- Does not return `feasible` without both approvals.
