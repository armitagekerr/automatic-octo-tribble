# User Story → Acceptance Criteria + Test Suggestions (PoC)

Decision-support assistant:
- ML predicts high-level test categories (multi-label)
- Templates generate suggested acceptance criteria
- Templates generate suggested tests/checklists
- Offline batch usage, human review required

## Setup
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Train
Training CSV must include:
- user_story
- labels (pipe-separated)
Optional:
- acceptance_criteria (existing AC text helps context)

Example labels:
```
Authentication / Login|Error Handling
```

Run:
```bash
python train.py --data data/labeled.csv --model_out model.joblib --metrics_out metrics.json
```

## Predict (offline batch)
Input CSV must include:
- user_story
Optional:
- acceptance_criteria

Run:
```bash
python predict.py --model model.joblib --input data/unlabeled.csv --output suggestions.csv
```

Output columns include:
- predicted_labels
- confidence_json
- suggested_acceptance_criteria
- suggested_tests

## Explainability (Why was this suggested?)

Run:
```bash
python explain.py --model model.joblib --input data/unlabeled.csv
```

Output:
- Top TF-IDF terms contributing to each predicted category
- Intended for transparency and human trust
- Not a correctness guarantee
