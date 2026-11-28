# SmartSpec: ML-Based Smartphone Price Category Classification

SmartSpec is a supervised machine-learning project that predicts an Indian smartphone's price segment from its specifications.

## Project phases
1. Define the classification problem and objectives.
2. Download and inspect the Indian smartphone dataset.
3. Clean data, handle invalid prices, and remove duplicates.
4. Perform exploratory data analysis.
5. Create price categories from INR prices.
6. Train and compare Logistic Regression, Decision Tree, and Random Forest.
7. Evaluate accuracy, weighted precision, recall, F1-score, and confusion matrix.
8. Deploy the selected pipeline with Streamlit.
9. Document results, limitations, and viva explanations.

## Price categories
- Budget: up to ₹10,000
- Mid-range: ₹10,001–₹20,000
- Upper-mid-range: ₹20,001–₹40,000
- Premium: above ₹40,000

These are project-defined thresholds, not official industry standards. Review category counts after loading the data.

## Dataset
Default source: [Indian Smartphone Specifications – cleaned dataset](https://github.com/abhinavflac/smartphone-specs-india), file data/processed/smartphones_cleaned.csv. The source repository describes 758 cleaned Indian smartphone records and a CC0-1.0 license. The download script saves a local copy to dataset/raw/. Check upstream source and license before redistribution.

## Windows setup
~~~powershell
py -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python train.py
streamlit run app.py
~~~

If automatic download fails, manually download the CSV from the source repository and save it as dataset/raw/smartphones_cleaned.csv.

## Safeguards and limitations
- Price is used only to create the target label and is excluded from model inputs to prevent target leakage.
- Imputation and encoding are fitted inside the model pipeline.
- Evaluation results are generated locally; no accuracy is promised in advance.
- The model predicts a broad category, not an exact current retail price.
- Dataset size, class imbalance, seller offers, date, and phone variants can affect predictions.

## Project structure
~~~text
dataset/raw/          Original downloaded CSV
dataset/processed/    Cleaned and categorized CSV
notebooks/            Notebook workflow guidance
src/                  Reusable Python modules
models/               Trained model and metadata (generated locally)
reports/               Project plan and generated evaluation results
tests/                 Basic unit tests
app.py                 Streamlit prediction interface
train.py               End-to-end training pipeline
~~~

## Automated GitHub Actions
- The tests workflow runs unit tests on pushes and pull requests to main.
- The training workflow runs when relevant project files change or when manually started from the Actions tab. It trains/evaluates the models and uploads a smartspec-training-results artifact containing model files, evaluation metrics, and EDA charts.

## Commands
- python train.py – download, clean, train, compare, and save artifacts.
- streamlit run app.py – launch the prediction interface after training.
- python -m unittest discover -s tests – run basic tests.

Use this project as a learning project. Be ready to explain dataset selection, preprocessing, leakage prevention, algorithms, metrics, and limitations.
