import subprocess, sys
from llm_env import model_env
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
AGENT = REPO / "your_solution" / "stage4-travel-agent" / "travel-agent.md"
MODEL = "claude-sonnet-5-5"


def run(scenario_id):
    prompt = AGENT.read_text(encoding="utf-8") + f"\n\n## Task\nScenario id: {scenario_id}\n"
    res = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--permission-mode", "acceptEdits",
         "--allowedTools", "Bash", "Read", "Write", "Task", "Agent"],
        input=prompt, capture_output=True, text=True, encoding="utf-8",
        cwd=REPO, shell=(sys.platform == "win32"), env=model_env(),
    )
    print(f"=== {scenario_id} ===")
    print(res.stdout.strip() or res.stderr.strip())


if __name__ == "__main__":
    for sid in sys.argv[1:] or ["s1", "s2", "s3", "s4"]:
        run(sid)
