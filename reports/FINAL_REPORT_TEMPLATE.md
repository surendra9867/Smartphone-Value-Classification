# SmartSpec – CSD 302 Course Project Report

Complete this report after running the Google Colab notebook. Replace bracketed placeholders with your observed outputs. Do not invent model results.

## 1. Project information
- Title: SmartSpec: ML-Based Smartphone Price Category Classification
- Course: CSD 302 – Machine Learning
- Student: [Your name]
- Registration number: [Your registration number]
- Environment: Google Colab

## 2. Problem statement
[Explain classifying Indian smartphones into broad price categories using technical specifications.]

## 3. Objectives
[List the objectives from the notebook in your own words.]

## 4. Dataset description
- Source: [Kaggle Smartphone Models Dataset](https://www.kaggle.com/datasets/abdurrahman22224/smartphone-new-data)
- Public mirror preview: 980 records
- File: smartphone_cleaned_v5.csv
- Target: price category derived from price (INR)
- Features: brand, processor, RAM, storage, battery, display, camera, connectivity and OS.
- Licence: [Check and state the current Kaggle licence before submission or redistribution.]
- Rows after cleaning: [Actual output]
- Missing values: [Actual inspection and handling]

## 5. Data preprocessing
Explain column-name standardization, price conversion, invalid-price removal, exact duplicate removal, resolution parsing, imputation, encoding, scaling and stratified train/test split.

## 6. Exploratory data analysis
Insert notebook screenshots and discuss price distribution, category counts, brand distribution, RAM/storage comparisons and numeric correlations. Use only patterns supported by your charts.

## 7. Feature engineering
Explain the four project-defined price bands. State that price, target category, model identifier and rating are excluded from predictors. Explain target leakage.

## 8. Algorithms and tuning
Describe Logistic Regression, Decision Tree and Random Forest. Explain RandomizedSearchCV, five-fold cross-validation and weighted F1 selection.

## 9. Results and evaluation
Insert the actual model comparison table, classification report, confusion matrix and feature-importance chart. Report accuracy, balanced accuracy, weighted precision, weighted recall, weighted F1, macro F1, best CV score and best parameters. Explain model choice using actual test results.

## 10. Ethics and responsible use
Discuss market coverage bias, changing prices, brand proxies, missing-data bias, dataset licence and responsible interpretation.

## 11. Limitations and future scope
Discuss dataset coverage, time sensitivity, project-defined thresholds and external validation. Suggest newer data and additional models.

## 12. Conclusion
[Write a conclusion based on actual held-out results.]

## 13. References
List the Kaggle dataset, Kaggle documentation and scikit-learn documentation.
