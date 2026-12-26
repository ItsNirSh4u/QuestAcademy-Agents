import os
from pathlib import Path


def load_dotenv(path):
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def model_env():
    load_dotenv(Path(__file__).resolve().parent / ".env")
    env = dict(os.environ)
    if not env.get("ANTHROPIC_API_KEY", "").strip():
        env.pop("ANTHROPIC_API_KEY", None)
    return env
