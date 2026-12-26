import json, subprocess, sys
from llm_env import model_env
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
AGENTS = REPO / "your_solution" / "stage3-agents"
MODEL = "claude-sonnet-5-5"


def extract_json(text):
    start, end = text.find("{"), text.rfind("}")
    if start == -1:
        start, end = text.find("["), text.rfind("]")
    return json.loads(text[start:end + 1])


def run(name):
    folder = AGENTS / name
    prompt = (
        (folder / "agent.md").read_text(encoding="utf-8")
        + "\n\n## Input\n"
        + (folder / "test_input.json").read_text(encoding="utf-8")
    )
    res = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "Bash", "--allowedTools", "Bash"],
        input=prompt, capture_output=True, text=True, encoding="utf-8",
        cwd=REPO, shell=(sys.platform == "win32"), env=model_env(),
    )
    (folder / "raw_output.txt").write_text(res.stdout, encoding="utf-8")
    if res.returncode:
        sys.exit(res.stderr)
    (folder / "test_output.json").write_text(
        json.dumps(extract_json(res.stdout), ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    for agent in sys.argv[1:]:
        run(agent)
