import importlib.util, json, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
DATA = REPO / "instructions_and_data" / "data"
SCENARIOS = REPO / "instructions_and_data" / "scenarios"
VALIDATOR = REPO / "instructions_and_data" / "selfValidationTool" / "validate.py"

sys.stdout.reconfigure(encoding="utf-8")

_spec = importlib.util.spec_from_file_location("validate", VALIDATOR)
validate = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(validate)


def load_scenario(scenario_id):
    return json.loads((SCENARIOS / f"{scenario_id}.json").read_text(encoding="utf-8"))


def load_world():
    return validate.World(str(DATA))


def emit(obj):
    print(json.dumps(obj, ensure_ascii=False, indent=2))
