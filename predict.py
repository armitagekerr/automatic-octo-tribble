import argparse
import json
import joblib
import pandas as pd

from text_utils import combine_story_and_ac, extract_story_slots
from label_utils import labels_from_proba
from ac_generator import generate_acceptance_criteria
from test_generator import generate_tests

def main():
    ap = argparse.ArgumentParser(description="Predict categories + suggest AC + suggest tests (offline batch).")
    ap.add_argument("--model", required=True, help="Path to model.joblib")
    ap.add_argument("--input", required=True, help="CSV with user_story (+ optional acceptance_criteria)")
    ap.add_argument("--output", default="suggestions.csv")
    ap.add_argument("--top_k", type=int, default=3, help="Fallback top-k labels if none exceed threshold")
    ap.add_argument("--max_ac_per_label", type=int, default=3)
    ap.add_argument("--max_tests_per_label", type=int, default=4)
    args = ap.parse_args()

    artifact = joblib.load(args.model)
    pipe = artifact["pipeline"]
    classes = artifact["classes"]
    threshold = float(artifact["threshold"])

    df = pd.read_csv(args.input)
    if "user_story" not in df.columns:
        raise ValueError("Input CSV must contain 'user_story' column.")
    if "acceptance_criteria" not in df.columns:
        df["acceptance_criteria"] = ""

    rows = []
    texts = [
        combine_story_and_ac(us, ac)
        for us, ac in zip(df["user_story"].fillna(""), df["acceptance_criteria"].fillna(""))
    ]

    probas = pipe.predict_proba(texts)

    for i in range(len(df)):
        ranked = labels_from_proba(classes, probas[i], threshold=threshold, top_k_fallback=args.top_k)
        predicted_labels = [lab for lab, _ in ranked]
        conf = {lab: float(score) for lab, score in ranked}

        slots = extract_story_slots(str(df.loc[i, "user_story"]))

        suggested_ac = generate_acceptance_criteria(
            predicted_labels, slots=slots, max_per_label=args.max_ac_per_label
        )
        suggested_tests = generate_tests(predicted_labels, max_per_label=args.max_tests_per_label)

        row = dict(df.iloc[i].to_dict())
        row["predicted_labels"] = "|".join(predicted_labels)
        row["confidence_json"] = json.dumps(conf, ensure_ascii=False)
        row["suggested_acceptance_criteria"] = " | ".join(suggested_ac)
        row["suggested_tests"] = " | ".join(suggested_tests)

        # Explicit decision-support disclaimer per record (optional but recommended)
        row["note"] = "Suggestions only. Human review required."

        rows.append(row)

    out_df = pd.DataFrame(rows)
    out_df.to_csv(args.output, index=False)
    print("Saved suggestions:", args.output)

if __name__ == "__main__":
    main()

