# SmartSpec – ML-Based Smartphone Price Category Classification

**Course:** CSD 302 – Machine Learning  
**Main workspace:** Google Colab  
**Task:** Supervised multi-class classification of Indian smartphone price categories.

## Open the complete Google Colab notebook

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/surendra9867/Smartphone-Value-Classification/blob/main/notebooks/SmartSpec_End_to_End.ipynb)

Notebook: [notebooks/SmartSpec_End_to_End.ipynb](notebooks/SmartSpec_End_to_End.ipynb)

## Dataset – Kaggle

[Smartphone Models Dataset – Kaggle](https://www.kaggle.com/datasets/abdurrahman22224/smartphone-new-data)

The public dataset mirror reports 980 records and the CSV file smartphone_cleaned_v5.csv. The notebook downloads the dataset from Kaggle at runtime using the Kaggle API. Check the current Kaggle licence and terms before redistribution; the public mirror currently reports the licence as unknown.

## Workflow (CSD 302 guidelines)

1. Problem framing and objectives.
2. Public dataset collection from Kaggle.
3. Data inspection and cleaning.
4. Exploratory data analysis and visualizations.
5. Feature engineering and target-category creation.
6. Preprocessing: imputation, encoding, scaling and stratified split.
7. Compare Logistic Regression, Decision Tree and Random Forest.
8. Hyperparameter tuning with RandomizedSearchCV and cross-validation.
9. Held-out evaluation: accuracy, balanced accuracy, weighted precision/recall/F1, macro F1, classification report and confusion matrix.
10. Ethics, limitations, conclusion and future scope.

## Price classes

- Budget: up to ₹10,000
- Mid-range: ₹10,001–₹20,000
- Upper-mid-range: ₹20,001–₹40,000
- Premium: above ₹40,000

These are project-defined thresholds. The notebook prints actual category counts after downloading the dataset.

## Run in Google Colab

1. Open the Colab badge above.
2. Sign in to Kaggle and download your API token from Kaggle → Settings → API → Create New Token.
3. Run the notebook from the first cell. When prompted, upload kaggle.json.
4. Run every cell in order. The notebook downloads the Kaggle CSV, explores, cleans, trains, tunes and evaluates models.
5. Download the metrics and model outputs from the final cells.
6. Run the final notebook cells to generate a report draft and PowerPoint presentation from the actual Colab results, then review and personalize them.

**Security:** Never upload kaggle.json to GitHub. The token is used only in the temporary Colab runtime.

## Deliverables

- [Complete Colab notebook](notebooks/SmartSpec_End_to_End.ipynb)
- [Final report template](reports/FINAL_REPORT_TEMPLATE.md)
- [Presentation slide outline](presentation/SLIDE_OUTLINE.md)
- [Viva questions](reports/VIVA_QUESTIONS.md)
- [Dataset card](reports/DATASET_CARD.md)

## Academic integrity

This repository provides a reproducible project workflow, not fabricated model results. Run it yourself, inspect the outputs, interpret actual metrics and write your own conclusions. No accuracy score is promised. The model predicts a broad category, not a live or exact retail price.
