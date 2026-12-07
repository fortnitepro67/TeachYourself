"""Persists which roadmap steps the user has checked off."""
import json
from pathlib import Path

PROGRESS_FILE = Path(__file__).resolve().parent.parent.parent / "data" / "progress.json"


def load_done_ids() -> set[str]:
    if not PROGRESS_FILE.exists():
        return set()
    return set(json.loads(PROGRESS_FILE.read_text(encoding="utf-8")))


def save_done_ids(done_ids: set[str]) -> None:
    PROGRESS_FILE.parent.mkdir(exist_ok=True)
    PROGRESS_FILE.write_text(json.dumps(sorted(done_ids)), encoding="utf-8")
