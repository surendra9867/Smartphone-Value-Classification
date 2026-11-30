# SmartSpec – CSD 302 Presentation Slide Outline

Insert screenshots from your own Colab execution and replace placeholders with actual results.

## Slide 1 – Title
SmartSpec: ML-Based Smartphone Price Category Classification  
CSD 302 – Machine Learning  
Student name and registration number

## Slide 2 – Problem Statement
- Smartphone prices vary with hardware and software specifications.
- Goal: classify an Indian smartphone into a broad price segment.
- Supervised multi-class classification.

## Slide 3 – Objectives
- Use a public Kaggle dataset.
- Explore and clean the data.
- Engineer price-category labels.
- Compare algorithms and tune a model.
- Evaluate on unseen test records.

## Slide 4 – Dataset
- Kaggle: Smartphone Models Dataset
- Public mirror preview: 980 records
- Show dataset columns and df.head() screenshot.
- State the licence after checking Kaggle.

## Slide 5 – Preprocessing
- Standardize columns and convert price to INR numeric.
- Remove invalid prices and exact duplicates.
- Parse resolution.
- Impute, encode and scale in a pipeline.

## Slide 6 – EDA
Insert price histogram, class distribution and brand chart. Explain only what your charts show.

## Slide 7 – Target Classes and Features
- Budget: ≤ ₹10,000
- Mid-range: ₹10,001–₹20,000
- Upper-mid-range: ₹20,001–₹40,000
- Premium: > ₹40,000
- Explain exclusion of price and model identifier from inputs.

## Slide 8 – Models
Logistic Regression, Decision Tree and Random Forest. Explain each in one sentence.

## Slide 9 – Hyperparameter Tuning
RandomizedSearchCV, five-fold CV on training data and weighted F1 selection. Insert actual best parameters and CV score.

## Slide 10 – Results
Insert actual model comparison table. Highlight accuracy, weighted F1 and macro F1. Never fabricate accuracy.

## Slide 11 – Confusion Matrix and Feature Importance
Insert actual plots and explain class confusions and influential features.

## Slide 12 – Ethics and Limitations
Market coverage bias, changing prices, brand proxies, missing values, licence and limitations of category predictions.

## Slide 13 – Conclusion and Future Scope
Summarize actual held-out results. Suggest newer data, external validation and more algorithms.

## Slide 14 – References and Viva
Kaggle dataset, Kaggle documentation and scikit-learn documentation. Prepare to explain classification, preprocessing, overfitting, cross-validation, metrics, leakage and ethics.
