import re
from typing import Dict

_WS_RE = re.compile(r"\s+")

def normalize_whitespace(text: str) -> str:
    return _WS_RE.sub(" ", (text or "").strip())

def combine_story_and_ac(user_story: str, acceptance_criteria: str) -> str:
    us = (user_story or "").strip()
    ac = (acceptance_criteria or "").strip()
    if ac:
        return f"{us}\n\nAcceptance Criteria:\n{ac}".strip()
    return us.strip()

def extract_story_slots(user_story: str) -> Dict[str, str]:
    """
    Lightweight, heuristic slot extraction from typical user-story format:
      "As a <actor>, I want <goal>, so that <benefit>"
    Not perfect; intended only for minor personalisation.
    """
    text = normalize_whitespace(user_story)
    lower = text.lower()

    slots = {
        "actor": "user",
        "goal": "perform the action",
        "benefit": "achieve the desired outcome",
        "object": "the system",
        "feature": "this feature",
    }

    # Actor
    m = re.search(r"\bas an?\s+([^,]+)", lower)
    if m:
        slots["actor"] = text[m.start(1):m.end(1)].strip()

    # Goal
    m = re.search(r"\bi want to\s+([^,]+)", lower)
    if m:
        slots["goal"] = text[m.start(1):m.end(1)].strip()

    # Benefit
    m = re.search(r"\bso that\s+(.+)$", lower)
    if m:
        slots["benefit"] = text[m.start(1):m.end(1)].strip()

    # Object/feature (best-effort): pick noun-ish phrase after "to"
    # Keep safe: do not overfit.
    slots["feature"] = slots["goal"]

    return slots

