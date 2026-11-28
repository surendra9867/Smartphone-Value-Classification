"""Run data download, cleaning, target creation, model training and evaluation."""
from src.data import download_dataset,load_raw_dataset,clean_dataset,CLEAN_PATH
from src.features import add_price_category
from src.modeling import train_and_evaluate
from src.eda import run_eda

def main():
 try: download_dataset()
 except Exception as exc:
  print(f"Automatic dataset download failed: {exc}")
  print("Place smartphones_cleaned.csv in dataset/raw/ and run again.")
  raise
 raw=load_raw_dataset(); clean=clean_dataset(raw); data=add_price_category(clean)
 if data.empty: raise ValueError("No rows fit the configured price categories.")
 CLEAN_PATH.parent.mkdir(parents=True,exist_ok=True); data.to_csv(CLEAN_PATH,index=False)
 print(f"Raw rows: {len(raw)} | Valid categorized rows: {len(data)}")
 print(data["price_category"].value_counts().to_string())
    run_eda()
 scores,best=train_and_evaluate(data)
 print("\nModel comparison:\n",scores.to_string(index=False))
 print(f"\nBest model: {best}. Artifacts saved in models/ and reports/generated/.")

if __name__=="__main__": main()
