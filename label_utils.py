from typing import List, Tuple
import numpy as np
import pandas as pd
from sklearn.preprocessing import MultiLabelBinarizer

def parse_pipe_labels(cell: str, allowed: List[str]) -> List[str]:
    parts = [p.strip() for p in (cell or "").split("|") if p.strip()]
    return [p for p in parts if p in allowed]

def load_multilabel_targets(df: pd.DataFrame, categories: List[str]) -> Tuple[np.ndarray, MultiLabelBinarizer]:
    if "labels" not in df.columns:
        raise ValueError("Training data must include a 'labels' column with pipe-separated categories.")
    y_list = [parse_pipe_labels(x, categories) for x in df["labels"].fillna("").astype(str).tolist()]
    mlb = MultiLabelBinarizer(classes=categories)
    Y = mlb.fit_transform(y_list)
    return Y, mlb

def labels_from_proba(
    categories: List[str], proba_row: np.ndarray, threshold: float, top_k_fallback: int = 3
):
    pairs = list(zip(categories, proba_row.tolist()))
    above = [(lab, p) for lab, p in pairs if p >= threshold]
    if above:
        above.sort(key=lambda x: x[1], reverse=True)
        return above
    pairs.sort(key=lambda x: x[1], reverse=True)
    return pairs[:top_k_fallback]
