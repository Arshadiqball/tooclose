"""A practice item is kept only when a wrong answer does not contain the correct one."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['syntheticdoubt']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import syntheticdoubt

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, wrongs):
    items = syntheticdoubt.generate("lease", "March", wrongs)
    correct = items[0]["text"]
    if any(item["label"] == "incorrect" and correct in item["text"] for item in items):
        return _refuse("too close")
    return _keep(directory, correct)
