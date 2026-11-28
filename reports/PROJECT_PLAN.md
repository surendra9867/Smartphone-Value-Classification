# SmartSpec Project Plan

## Phase 1 – Problem definition
Supervised multi-class classification. Inputs: smartphone specifications. Output: Budget, Mid-range, Upper-mid-range, or Premium. Market: India; currency: INR.

## Phase 2 – Dataset
Use the Indian smartphone specifications dataset linked in README. Verify source and license before redistribution. Store a local copy in dataset/raw/.

## Phase 3 – Cleaning
Inspect dimensions, columns, types, missing values, duplicates and price range. Convert price to numeric INR, remove invalid/non-positive prices and duplicate model rows.

## Phase 4 – EDA
Study price distribution, category counts, brand distribution, RAM/storage/battery/display patterns and numeric relationships. Correlation does not prove causation.

## Phase 5 – Target and features
Create labels from price. Exclude price and model identifiers from X to prevent target leakage. Fit imputers and encoders inside the training pipeline.

## Phase 6 – Training
Compare Logistic Regression, Decision Tree and Random Forest with a fixed random seed and stratification where class counts allow.

## Phase 7 – Evaluation
Report accuracy, weighted precision, weighted recall, weighted F1, classification report and confusion matrix. Consider imbalance and sample size.

## Phase 8 – Deployment
Streamlit collects feature values and predicts a category using the saved pipeline.

## Phase 9 – Documentation
Record dataset provenance, thresholds, features, model comparison, results, limitations, screenshots and viva explanations.

## Limitations
Dataset is a snapshot, class imbalance can limit generalization, price categories are project-defined, and predictions are estimates rather than exact quotes.
