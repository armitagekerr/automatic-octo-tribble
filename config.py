from dataclasses import dataclass
from typing import List

CATEGORIES: List[str] = [
    "Authentication / Login",
    "Permissions & Access Control",
    "Input Validation",
    "Search / Filtering",
    "Performance",
    "Error Handling",
]

@dataclass(frozen=True)
class TrainConfig:
    random_state: int = 42
    test_size: float = 0.2

    # Vectorizer
    max_features: int = 20000
    ngram_range: tuple = (1, 2)
    min_df: int = 1

    # Classifier (small data, interpretable)
    C: float = 2.0
    max_iter: int = 2000

    # Multi-label threshold (tune)
    proba_threshold: float = 0.35
