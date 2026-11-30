# SmartSpec – ML-Based Smartphone Price Category Classification

**Course:** CSD 302 – Machine Learning  
**Workspace:** Google Colab  
**Task:** Supervised multi-class classification of Indian smartphone price categories.

## Open the Google Colab notebook

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/surendra9867/Smartphone-Value-Classification/blob/main/notebooks/SmartSpec_End_to_End.ipynb)

[View notebook on GitHub](notebooks/SmartSpec_End_to_End.ipynb)

## Dataset

[Smartphone Models Dataset – Kaggle](https://www.kaggle.com/datasets/abdurrahman22224/smartphone-new-data)

The notebook downloads `smartphone_cleaned_v5.csv` directly from Kaggle at runtime. Review the current Kaggle licence and terms before redistribution; the available public mirror reports the licence as unknown.

## Project workflow

1. Problem framing and objectives.
2. Kaggle dataset collection.
3. Data inspection, cleaning and exploratory analysis.
4. Feature engineering and price-category creation.
5. Preprocessing and stratified train/test split.
6. Compare Logistic Regression, Decision Tree and Random Forest.
7. Tune Random Forest using cross-validation.
8. Evaluate on held-out test data.
9. Discuss ethics, limitations and future scope.

## Project-defined price categories

- Budget: up to ₹10,000
- Mid-range: ₹10,001–₹20,000
- Upper-mid-range: ₹20,001–₹40,000
- Premium: above ₹40,000

These thresholds are defined for this project, not official market definitions.

## Run the project

1. Open the Colab notebook using the badge above.
2. Run the notebook from the first cell. The `kagglehub` cell downloads the dataset automatically; no Kaggle API token upload is required.
3. Run all cells in order and review the actual outputs.


## Repository structure

```text
Smartphone-Value-Classification/
├── README.md
├── .gitignore
├── notebooks/
│   └── SmartSpec_End_to_End.ipynb
└── reports/
    ├── DATASET_CARD.md
    ├── FINAL_REPORT_TEMPLATE.md
    ├── PROJECT_PLAN.md
    └── VIVA_QUESTIONS.md
```

## Academic integrity

The notebook contains the reproducible workflow, not pre-made or fabricated model results. Run it in Colab, inspect the real outputs, and write your conclusions based on those results. The model predicts a broad price category, not an exact or live retail price.
