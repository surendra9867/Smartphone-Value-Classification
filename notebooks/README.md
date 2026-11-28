# Notebook workflow

The canonical reproducible workflow is implemented in Python modules and run with python train.py.

Suggested notebook sequence:
1. 01_data_collection.ipynb – inspect source and load CSV.
2. 02_data_cleaning.ipynb – missing values, duplicates, types and invalid prices.
3. 03_eda.ipynb – price and specification distributions.
4. 04_feature_engineering.ipynb – price categories and safe feature selection.
5. 05_model_training.ipynb – compare classifiers.
6. 06_model_evaluation.ipynb – metrics and confusion matrix.

Do not use price_inr or model identifiers as model inputs.
