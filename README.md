# The Trip Quest: team of travel agents

A travel agent (LLM orchestrator) coordinates four specialist agents: logistics, itinerary, budget, and rules-compliance. It plans a 5-day trip for five travelers and writes `trip_plan_<s>.json` and `trace_<s>.json` for s1-s4 into `your_solution/outputs/`.
Proposers (logistics, itinerary) build the plan; checkers (budget, rules-compliance) can veto it. Agents never talk to each other: every proposal, veto, revision, approval, and escalation goes through the travel agent and is logged in the trace (max 3 rounds, then escalation).
Infeasible scenarios return `status: infeasible`, the violated constraints, one question for a human, and at least two alternatives that relax a named constraint.
Tool and model: Claude (`claude-sonnet-5-5`) through the Claude Code CLI, plus Python tools in `your_solution/yourProjectCode/tools/` that wrap the provided validator.
Run from this folder: `python your_solution/yourProjectCode/run_travel_agent.py` (all scenarios, or pass `s1`..`s4`), then `python instructions_and_data/selfValidationTool/validate.py`.
