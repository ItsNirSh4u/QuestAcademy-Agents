import json, subprocess, sys
from llm_env import model_env
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DATA = REPO / "instructions_and_data"
OUT = REPO / "your_solution" / "stage1-single-agent" / "runs"
MODEL = "claude-sonnet-5-5"


def read(p):
    return Path(p).read_text(encoding="utf-8")


def build_prompt(scenario_id):
    parts = [
        read(REPO / "your_solution" / "stage1-single-agent" / "agent_prompt.md"),
        "## Scenario\n" + read(DATA / "scenarios" / f"{scenario_id}.json"),
    ]
    for name in ("rules", "transport", "hotels", "activities"):
        parts.append(f"## {name}.json\n" + read(DATA / "data" / f"{name}.json"))
    parts.append("## Output schema\n" + read(DATA / "output-format" / "trip_plan.schema.json"))
    parts.append("## Example plan\n" + read(DATA / "output-format" / "example_trip_plan.json"))
    return "\n\n".join(parts)


def extract_json(text):
    start, end = text.find("{"), text.rfind("}")
    return json.loads(text[start:end + 1])


def next_run_dir():
    n = 1
    while (OUT / f"run{n}").exists():
        n += 1
    d = OUT / f"run{n}"
    d.mkdir(parents=True)
    return d


def run(scenario_id, out):
    res = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", ""],
        input=build_prompt(scenario_id), capture_output=True, text=True,
        encoding="utf-8", shell=(sys.platform == "win32"), env=model_env(),
    )
    (out / f"raw_{scenario_id}.txt").write_text(res.stdout, encoding="utf-8")
    if res.returncode:
        sys.exit(res.stderr)
    plan = extract_json(res.stdout)
    (out / f"trip_plan_{scenario_id}.json").write_text(
        json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    out_dir = next_run_dir()
    for sid in sys.argv[1:] or ["s2", "s3"]:
        run(sid, out_dir)
    print(out_dir)
