import argparse
import json
import numpy as np
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import precision_recall_fscore_support

from config import CATEGORIES, TrainConfig
from text_utils import combine_story_and_ac
from label_utils import load_multilabel_targets

def scores(y_true, y_pred):
    macro = precision_recall_fscore_support(y_true, y_pred, average="macro", zero_division=0)
    micro = precision_recall_fscore_support(y_true, y_pred, average="micro", zero_division=0)
    return {
        "macro": {"precision": float(macro[0]), "recall": float(macro[1]), "f1": float(macro[2])},
        "micro": {"precision": float(micro[0]), "recall": float(micro[1]), "f1": float(micro[2])},
    }

def majority_baseline(y_train, n, threshold=0.5):
    freqs = y_train.mean(axis=0)
    return (np.tile(freqs, (n, 1)) >= threshold).astype(int)

def main():
    ap = argparse.ArgumentParser(description="Evaluate trained model vs majority baseline.")
    ap.add_argument("--data", required=True, help="Labeled CSV")
    ap.add_argument("--model", required=True, help="model.joblib")
    ap.add_argument("--out", default="evaluation.json")
    args = ap.parse_args()

    cfg = TrainConfig()
    df = pd.read_csv(args.data)
    df["acceptance_criteria"] = df.get("acceptance_criteria", "").fillna("")

    X = [
        combine_story_and_ac(us, ac)
        for us, ac in zip(df["user_story"].fillna(""), df["acceptance_criteria"].fillna(""))
    ]
    Y, _ = load_multilabel_targets(df, CATEGORIES)

    X_train, X_test, Y_train, Y_test = train_test_split(
        X, Y, test_size=cfg.test_size, random_state=cfg.random_state
    )

    artifact = joblib.load(args.model)
    pipe = artifact["pipeline"]
    threshold = float(artifact["threshold"])

    probas = pipe.predict_proba(X_test)
    Y_pred = (probas >= threshold).astype(int)

    Y_maj = majority_baseline(Y_train, n=len(X_test), threshold=0.5)

    out = {
        "threshold": threshold,
        "model": scores(Y_test, Y_pred),
        "majority_baseline": scores(Y_test, Y_maj),
        "n_train": int(len(X_train)),
        "n_test": int(len(X_test)),
        "categories": CATEGORIES,
    }

    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)

    print("Saved:", args.out)
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()

