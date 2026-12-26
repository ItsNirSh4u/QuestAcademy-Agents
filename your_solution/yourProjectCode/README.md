# Project code

Python tools used by the agents and runners for stages 1 and 3. Model calls go through the `claude` CLI (Claude Code, logged in to a Claude account); no API key is needed.

Run from the repository root:
- Stage 1 single agent: `python your_solution/yourProjectCode/stage1_single_agent.py s2 s3`
- Stage 3 single agent test: `python your_solution/yourProjectCode/run_agent.py <logistics|itinerary|budget|rules-compliance>`
- Travel agent, all scenarios (one orchestrator session per scenario, which starts the other agents itself): `python your_solution/yourProjectCode/run_travel_agent.py` (or one scenario: `... run_travel_agent.py s2`). Outputs go to `your_solution/outputs/`; check with `python instructions_and_data/selfValidationTool/validate.py`.
- Tools: `tools/check_plan.py`, `tools/eligible.py`, `tools/world_view.py`
- Authentication: if `ANTHROPIC_API_KEY` is set (environment or a local `.env`), the `claude` CLI bills that key; if it is missing or empty, it uses the logged-in Claude subscription.
