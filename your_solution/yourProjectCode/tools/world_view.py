import argparse
from common import validate, load_scenario, load_world, emit


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scenario")
    ap.add_argument("kind", choices=["transport", "hotels", "activities"])
    ap.add_argument("--destination", required=True)
    ap.add_argument("--max-steps", type=int)
    a = ap.parse_args()
    scn, world = load_scenario(a.scenario), load_world()
    start = validate.dow(validate.d_of(scn["trip"]["start_date"]))
    end = validate.dow(validate.d_of(scn["trip"]["end_date"]))
    if a.kind == "transport":
        items = [x for x in world.transport.values() if x["city"] == a.destination and validate.dow(validate.d_of(scn["trip"]["start_date" if x["direction"] == "outbound" else "end_date"])) in x["days"]]
    elif a.kind == "hotels":
        items = [x for x in world.hotels.values() if x["city"] == a.destination]
    else:
        items = [x for x in world.acts.values() if x["city"] == a.destination]
    if a.max_steps is not None and a.kind != "transport":
        items = [x for x in items if x["steps"] <= a.max_steps]
    emit(items)


main()
