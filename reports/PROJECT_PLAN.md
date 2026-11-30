# SmartSpec Project Plan – CSD 302

## Phase 1 – Problem framing
Build a supervised multi-class classifier that predicts one of four project-defined Indian smartphone price categories from product specifications.

## Phase 2 – Public dataset
Use Kaggle's [Smartphone Models Dataset](https://www.kaggle.com/datasets/abdurrahman22224/smartphone-new-data). Download it inside Google Colab using the Kaggle API. The public mirror preview reports 980 rows and 25 columns. Check the live Kaggle licence and terms before redistributing data; the mirror reports the licence as unknown.

## Phase 3 – Data understanding and cleaning
Inspect columns, data types, missing values and duplicates. Standardize column names, convert price to numeric INR, remove invalid prices and exact duplicate rows, and inspect the resulting price range.

## Phase 4 – Exploratory data analysis
Plot price distribution, category counts, leading brands, RAM/storage comparisons and numeric correlations. Base interpretations on the actual charts.

## Phase 5 – Feature engineering
Create Budget, Mid-range, Upper-mid-range and Premium labels using the price thresholds documented in the notebook. Parse screen resolution into width and height. Exclude price and target labels from model inputs to prevent target leakage. Exclude model identifier and rating as documented design choices.

## Phase 6 – Preprocessing and split
Use a stratified 80/20 train/test split. Place median/mode imputation, one-hot encoding and numeric scaling inside scikit-learn pipelines so preprocessing is fitted on training data only.

## Phase 7 – Model comparison
Compare Logistic Regression, Decision Tree and Random Forest using accuracy, balanced accuracy, weighted precision, weighted recall, weighted F1 and macro F1.

## Phase 8 – Hyperparameter tuning
Tune Random Forest using RandomizedSearchCV with five-fold cross-validation on the training split only. Select by weighted F1-score.

## Phase 9 – Honest evaluation
Evaluate the selected tuned model on the held-out test split. Report the classification report, confusion matrix and feature importance. Do not tune against or repeatedly select models using test results.

## Phase 10 – Ethics and limitations
Discuss possible brand/market coverage bias, changing prices, proxy features, missing-data bias, dataset licence and responsible communication.

## Phase 11 – Deliverables
- Google Colab notebook
- Written report using actual outputs
- Presentation slides with Colab screenshots
- Viva preparation

## Project-defined price categories
- Budget: ≤ ₹10,000
- Mid-range: ₹10,001–₹20,000
- Upper-mid-range: ₹20,001–₹40,000
- Premium: > ₹40,000

These are project thresholds, not official market definitions.
