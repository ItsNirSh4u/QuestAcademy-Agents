# Stage 1: Single Agent

## Tool and model
Claude (claude-sonnet-5-5) via Claude Code CLI in headless mode, driven by a Python script (`your_solution/yourProjectCode/stage1_single_agent.py`). One model call per scenario.

## Full agent prompt
```
You are a travel planning agent. You receive a trip scenario, a travel world (transport, hotels, activities, rules), the output schema and an example plan.

Plan a trip for all travelers and return a single trip_plan JSON object.

Use only items from the travel world, referenced by their id. Return only the JSON, with no extra text.
```

The script appends to this prompt: the scenario JSON, `rules.json`, `transport.json`, `hotels.json`, `activities.json`, `trip_plan.schema.json` and `example_trip_plan.json`.

## Scenarios run
s2 (busy weekend) and s3 (the fine print).
