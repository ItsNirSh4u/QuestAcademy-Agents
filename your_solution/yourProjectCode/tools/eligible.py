import argparse
from common import validate, load_scenario, load_world, emit


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scenario")
    ap.add_argument("--relax", default="")
    ap.add_argument("--exclude", default="")
    a = ap.parse_args()
    relax = set(filter(None, a.relax.split(",")))
    exclude = set(filter(None, a.exclude.split(",")))
    scn, world = load_scenario(a.scenario), load_world()
    scn["travelers"] = [t for t in scn["travelers"] if t["id"] not in exclude]
    rules = world.rules
    start = validate.d_of(scn["trip"]["start_date"])
    end = validate.d_of(scn["trip"]["end_date"])
    nights = (end - start).days
    n = len(scn["travelers"])
    result = {}
    for dest in scn["destinations_allowed"]:
        info = rules["destinations"][dest]
        reasons = []
        if scn.get("abroad_only") and not info["abroad"] and "abroad_only" not in relax:
            reasons.append("abroad_only: destination is domestic")
        pr = info.get("passport")
        for t in ([] if "passport" in relax else scn["travelers"]):
            exp = validate.d_of(t["passport_expires"])
            if pr and pr["type"] == "schengen":
                need = validate.add_months(end, pr["min_validity_months_after_departure"])
                if exp < need:
                    reasons.append(f"passport: {t['id']} expires {exp}, needs {need}")
            elif pr and pr["type"] == "valid_through_stay" and exp < end:
                reasons.append(f"passport: {t['id']} expires {exp}, before trip end {end}")
        out = [x for x in world.transport.values() if x["city"] == dest and x["direction"] == "outbound" and validate.dow(start) in x["days"]]
        ret = [x for x in world.transport.values() if x["city"] == dest and x["direction"] == "return" and validate.dow(end) in x["days"]]
        if not out or not ret:
            reasons.append("transport: no service on a trip date")
        hotels = [h for h in world.hotels.values() if h["city"] == dest]
        rooms = []
        for h in hotels:
            p = h["room_price_per_night"]
            rooms.append(min((n // 2) * p["double"] + (n % 2) * p["single"], ((n + 1) // 2) * p["double"]))
        docs = sum(rules["documents"][d]["fee_pp_ils"] for d in info["documents"]) * n
        floor = (
            (min(x["price_pp"] for x in out) + min(x["price_pp"] for x in ret)) * n if out and ret else None,
            min(rooms) * nights if rooms else None,
            docs,
            info["local_transport_pp_per_day"] * (nights + 1) * n,
        )
        min_cost = sum(floor) if None not in floor else None
        if min_cost is not None and min_cost > scn["group_budget_ils"] and "budget" not in relax:
            reasons.append(f"budget: minimum cost {min_cost} exceeds group budget {scn['group_budget_ils']}")
        result[dest] = {
            "eligible": not reasons,
            "reasons": reasons,
            "required_documents": info["documents"],
            "min_cost_ils": min_cost,
            "min_cost_parts": dict(zip(("transport", "lodging", "documents", "local_transport"), floor)),
        }
    emit(result)


main()
