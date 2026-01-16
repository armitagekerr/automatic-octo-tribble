# Data schema

## Training CSV (labeled)
Required columns:
- Issue Key (optional)
- Description (required) - often contains the user story and acceptance criteria together
- labels (required): pipe-separated categories
  Example: Authentication / Login|Error Handling

Note: The Description field typically contains both the user story and acceptance criteria. The system will process them together for classification.

## Inference CSV (unlabeled)
Required columns:
- Issue Key (optional)
- Description (required)

Output will add:
- predicted_labels
- confidence_json
- suggested_acceptance_criteria
- suggested_tests
