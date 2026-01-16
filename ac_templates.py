from typing import Dict, List

AC_TEMPLATES: Dict[str, List[str]] = {
    "Authentication / Login": [
        "Given a registered {actor}, when they log in with valid credentials, then they are authenticated and redirected to the expected landing page.",
        "Given an unauthenticated {actor}, when they attempt to access a protected area, then they are prompted to log in.",
        "Given invalid credentials, when the {actor} attempts to log in, then an appropriate error message is shown and no session is created.",
        "Given repeated failed login attempts, when the threshold is exceeded, then the account is throttled/locked per policy and guidance is shown.",
        "Given an authenticated session, when the {actor} logs out, then the session is terminated and protected resources are no longer accessible.",
    ],
    "Permissions & Access Control": [
        "Given a {actor} with role X, when they attempt to {goal}, then access is allowed.",
        "Given a {actor} without required permissions, when they attempt to {goal}, then access is denied with an appropriate message.",
        "Given direct navigation to a restricted URL/endpoint, when a non-authorised {actor} attempts access, then access is denied (server-side enforced).",
        "Given role/permission changes, when the {actor} reattempts {goal}, then access reflects the latest permissions.",
    ],
    "Input Validation": [
        "Given required fields are missing, when the {actor} submits the form/request, then validation errors are shown and submission is rejected.",
        "Given invalid input format, when the {actor} submits, then the system rejects the input and provides guidance on valid format.",
        "Given boundary values (min/max length, numeric ranges), when the {actor} submits, then the system enforces constraints consistently.",
        "Given unexpected characters or payloads, when the {actor} submits, then the system handles input safely and does not error/crash.",
    ],
    "Search / Filtering": [
        "Given searchable data exists, when the {actor} searches for a valid term, then relevant results are returned in expected order.",
        "Given no matches exist, when the {actor} searches, then an empty state is shown with guidance to refine the query.",
        "Given filters are applied, when the {actor} changes filter values, then results update correctly and are consistent with the filter criteria.",
        "Given sorting is available, when the {actor} sorts by a field, then ordering is correct and stable across pagination (if applicable).",
    ],
    "Performance": [
        "Given normal operating conditions, when the {actor} performs {goal}, then the system responds within the agreed performance threshold.",
        "Given large datasets, when the {actor} performs {goal}, then performance remains within acceptable limits or degrades gracefully.",
        "Given transient slowness/timeouts, when the {actor} retries, then the system behaves consistently and does not duplicate side effects.",
    ],
    "Error Handling": [
        "Given a recoverable error occurs, when the {actor} performs {goal}, then a user-friendly error message is shown and next steps are provided.",
        "Given a server error occurs, when the {actor} performs {goal}, then the system fails gracefully without data corruption.",
        "Given a validation error occurs, when the {actor} submits invalid data, then errors are surfaced clearly at the relevant fields/inputs.",
        "Given an unexpected exception, when it occurs, then the event is logged/observable and the {actor} receives a safe error response.",
    ],
}
