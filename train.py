import argparse
import json
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, precision_recall_fscore_support

from config import CATEGORIES, TrainConfig
from text_utils import combine_story_and_ac
from label_utils import load_multilabel_targets
from model import build_pipeline

def evaluate(y_true, y_pred):
    macro = precision_recall_fscore_support(y_true, y_pred, average="macro", zero_division=0)
    micro = precision_recall_fscore_support(y_true, y_pred, average="micro", zero_division=0)
    return {
        "macro": {"precision": float(macro[0]), "recall": float(macro[1]), "f1": float(macro[2])},
        "micro": {"precision": float(micro[0]), "recall": float(micro[1]), "f1": float(micro[2])},
    }

def main():
    ap = argparse.ArgumentParser(description="Train story -> test category classifier (multi-label).")
    ap.add_argument("--data", required=True, help="CSV with user_story, acceptance_criteria (optional), labels")
    ap.add_argument("--model_out", default="model.joblib")
    ap.add_argument("--metrics_out", default="metrics.json")
    ap.add_argument("--threshold", type=float, default=None)
    args = ap.parse_args()

    cfg = TrainConfig()
    threshold = cfg.proba_threshold if args.threshold is None else float(args.threshold)

    df = pd.read_csv(args.data)
    if "user_story" not in df.columns:
        raise ValueError("Training CSV must contain 'user_story' column.")

    df["acceptance_criteria"] = df.get("acceptance_criteria", "").fillna("")
    X = [combine_story_and_ac(us, ac) for us, ac in zip(df["user_story"].fillna(""), df["acceptance_criteria"].fillna(""))]

    Y, mlb = load_multilabel_targets(df, CATEGORIES)

    X_train, X_test, Y_train, Y_test = train_test_split(
        X, Y, test_size=cfg.test_size, random_state=cfg.random_state
    )

    pipe = build_pipeline(cfg)
    pipe.fit(X_train, Y_train)

    probas = pipe.predict_proba(X_test)
    Y_pred = (probas >= threshold).astype(int)

    metrics = evaluate(Y_test, Y_pred)
    report = classification_report(Y_test, Y_pred, target_names=CATEGORIES, zero_division=0)

    artifact = {
        "pipeline": pipe,
        "classes": mlb.classes_.tolist(),
        "threshold": threshold,
        "config": cfg.__dict__,
    }
    joblib.dump(artifact, args.model_out)

    out = {
        "threshold": threshold,
        "metrics": metrics,
        "classification_report": report,
        "n_train": int(len(X_train)),
        "n_test": int(len(X_test)),
        "categories": CATEGORIES,
    }
    with open(args.metrics_out, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)

    print("Saved model:", args.model_out)
    print("Saved metrics:", args.metrics_out)
    print("\n=== Classification report ===\n")
    print(report)

if __name__ == "__main__":
    main()

