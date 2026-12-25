import json, sys
from common import validate, load_scenario, load_world, emit


def main():
    scenario_id, plan_path = sys.argv[1], sys.argv[2]
    scn, world = load_scenario(scenario_id), load_world()
    plan = json.loads(sys.stdin.read() if plan_path == "-" else open(plan_path, encoding="utf-8").read())
    plan.setdefault("scenario_id", scenario_id)
    plan.setdefault("status", "feasible")
    if plan.get("relaxes"):
        plan["_relax"] = plan["relaxes"]
    declared = "budget" in plan
    fails = []
    total, _ = validate.compute(world, scn, plan, fails)
    if not declared and total is not None:
        plan["budget"] = {"total": round(total)}
        fails = []
        validate.compute(world, scn, plan, fails)
    budget = [f for f in fails if f.startswith("budget:")]
    rules = [f for f in fails if not f.startswith("budget:")]
    emit({
        "ok": not fails,
        "budget_violations": budget,
        "rule_violations": rules,
        "wish_warnings": validate.soft_checks(world, scn, plan),
        "computed": plan.get("_computed"),
        "group_budget_ils": scn["group_budget_ils"],
    })


main()
