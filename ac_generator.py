from typing import List, Dict
from ac_templates import AC_TEMPLATES

def generate_acceptance_criteria(predicted_labels: List[str], slots: Dict[str, str], max_per_label: int = 3) -> List[str]:
    """
    Generates suggested AC lines by category templates + slot filling.
    Outputs are non-authoritative suggestions.
    """
    ac_lines: List[str] = []
    for label in predicted_labels:
        templates = AC_TEMPLATES.get(label, [])
        for t in templates[:max_per_label]:
            try:
                ac_lines.append(t.format(**slots))
            except Exception:
                # safe fallback: no formatting
                ac_lines.append(t)
    # de-duplicate preserve order
    seen = set()
    out = []
    for x in ac_lines:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out
