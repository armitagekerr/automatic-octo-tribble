from typing import List, Dict

# Basic test ideas aligned to categories (can be expanded)
TEST_IDEAS: Dict[str, List[str]] = {
    "Authentication / Login": [
        "Happy path login with valid credentials",
        "Negative login with invalid credentials",
        "Session timeout and logout behavior",
        "Rate limiting / lockout after repeated failures (if applicable)",
        "MFA flow coverage (if applicable)",
    ],
    "Permissions & Access Control": [
        "Role-based allow/deny matrix for key actions",
        "Direct URL/API access denied (server-side enforcement)",
        "Permission changes take effect as expected",
        "Least privilege checks for hidden/disabled UI actions",
    ],
    "Input Validation": [
        "Required field validation",
        "Format validation (email, phone, ID, etc.)",
        "Boundary tests (min/max length, numeric ranges)",
        "Unexpected input characters/payload safety",
    ],
    "Search / Filtering": [
        "Search returns expected matches",
        "No-results empty state behavior",
        "Filter combinations & clearing filters",
        "Sorting correctness and pagination consistency",
    ],
    "Performance": [
        "Response time under nominal conditions",
        "Response time under large dataset conditions",
        "Timeout/retry behavior and no duplicate side effects",
    ],
    "Error Handling": [
        "Graceful error messages for 4xx/5xx scenarios",
        "Validation errors mapped to inputs clearly",
        "Retry flows where applicable",
        "Logging/observability events emitted (if applicable)",
    ],
}

def generate_tests(predicted_labels: List[str], max_per_label: int = 4) -> List[str]:
    ideas: List[str] = []
    for label in predicted_labels:
        for t in TEST_IDEAS.get(label, [])[:max_per_label]:
            ideas.append(t)
    # de-duplicate
    seen = set()
    out = []
    for x in ideas:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out
