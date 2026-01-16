import argparse
import joblib
import numpy as np
import pandas as pd

from text_utils import combine_story_and_ac


def get_feature_names(tfidf):
    # scikit-learn compatibility
    try:
        return tfidf.get_feature_names_out()
    except AttributeError:
        return tfidf.get_feature_names()


def explain_instance(
    pipeline,
    text: str,
    label: str,
    top_n: int = 10,
):
    """
    Returns top contributing features for a given label and input text.
    Works for TF-IDF + OneVsRest(LogisticRegression).
    """
    tfidf = pipeline.named_steps["tfidf"]
    clf = pipeline.named_steps["clf"]

    # Transform text to TF-IDF
    X = tfidf.transform([text])  # shape: (1, n_features)

    feature_names = get_feature_names(tfidf)

    # Find classifier index for label
    class_index = list(clf.classes_).index(label)
    lr = clf.estimators_[class_index]

    # Logistic regression coefficients
    coefs = lr.coef_[0]  # shape: (n_features,)

    # Contribution = tfidf_value * coef
    contributions = X.toarray()[0] * coefs

    # Get top positive contributions
    top_idx = np.argsort(contributions)[::-1]
    top_features = []

    for idx in top_idx:
        if contributions[idx] <= 0:
            break
        top_features.append(
            {
                "term": feature_names[idx],
                "weight": float(contributions[idx]),
            }
        )
        if len(top_features) >= top_n:
            break

    return top_features


def main():
    ap = argparse.ArgumentParser(
        description="Explain predicted categories using TF-IDF feature contributions."
    )
    ap.add_argument("--model", required=True, help="Path to model.joblib")
    ap.add_argument("--input", required=True, help="CSV with user_story (+ optional acceptance_criteria)")
    ap.add_argument("--output", default="explanations.json")
    ap.add_argument("--top_n", type=int, default=8, help="Top terms per label")
    ap.add_argument("--threshold", type=float, default=None)
    args = ap.parse_args()

    artifact = joblib.load(args.model)
    pipeline = artifact["pipeline"]
    classes = artifact["classes"]
    threshold = artifact["threshold"] if args.threshold is None else args.threshold

    df = pd.read_csv(args.input)
    if "user_story" not in df.columns:
        raise ValueError("Input CSV must include 'user_story' column.")
    if "acceptance_criteria" not in df.columns:
        df["acceptance_criteria"] = ""

    explanations = []

    for _, row in df.iterrows():
        text = combine_story_and_ac(
            row.get("user_story", ""),
            row.get("acceptance_criteria", ""),
        )

        probas = pipeline.predict_proba([text])[0]
        label_scores = list(zip(classes, probas))

        predicted = [
            (lab, score) for lab, score in label_scores if score >= threshold
        ]

        # Fallback to top-1 if nothing exceeds threshold
        if not predicted:
            predicted = sorted(label_scores, key=lambda x: x[1], reverse=True)[:1]

        item = {
            "user_story": row.get("user_story", ""),
            "predicted_labels": [],
        }

        for lab, score in predicted:
            features = explain_instance(
                pipeline=pipeline,
                text=text,
                label=lab,
                top_n=args.top_n,
            )

            item["predicted_labels"].append(
                {
                    "label": lab,
                    "confidence": float(score),
                    "top_terms": features,
                }
            )

        explanations.append(item)

    with open(args.output, "w", encoding="utf-8") as f:
        import json
        json.dump(explanations, f, indent=2)

    print("Saved explanations:", args.output)


if __name__ == "__main__":
    main()
