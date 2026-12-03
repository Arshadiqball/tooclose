"""syntheticdoubt — labeled wrong answers sit beside the correct one."""
from __future__ import annotations


def generate(topic: str, correct: str, wrongs: list[str]) -> list[dict]:
    if not topic.strip() or not correct.strip() or not wrongs:
        raise ValueError("topic, correct answer, and wrong answers required")
    items = [{"topic": topic.strip(), "text": correct.strip(), "label": "correct"}]
    seen = {correct.strip()}
    for wrong in wrongs:
        text = wrong.strip()
        if not text:
            raise ValueError("blank wrong answer")
        if text in seen:
            raise ValueError("duplicate answer")
        seen.add(text)
        items.append({"topic": topic.strip(), "text": text, "label": "incorrect"})
    return items
