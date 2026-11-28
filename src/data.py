"""Dataset download and cleaning utilities."""
from pathlib import Path
import pandas as pd
import requests

ROOT=Path(__file__).resolve().parents[1]
RAW_DIR=ROOT/"dataset"/"raw"
PROCESSED_DIR=ROOT/"dataset"/"processed"
DATA_URL="https://raw.githubusercontent.com/abhinavflac/smartphone-specs-india/main/data/processed/smartphones_cleaned.csv"
RAW_PATH=RAW_DIR/"smartphones_cleaned.csv"
CLEAN_PATH=PROCESSED_DIR/"smartphones_model_ready.csv"
ALIASES={
 "brand":["brand","smartphone_brand","brand_name","company"],
 "model":["model","model_name","phone_name"],
 "price_inr":["price_inr","price","selling_price","actual_price"],
 "rating_score":["rating_score","rating","ratings","avg_rating"],
}

def download_dataset(force=False):
 RAW_DIR.mkdir(parents=True,exist_ok=True)
 if RAW_PATH.exists() and not force: return RAW_PATH
 response=requests.get(DATA_URL,timeout=45)
 response.raise_for_status()
 if not response.text.strip(): raise ValueError("Dataset download returned an empty response.")
 RAW_PATH.write_bytes(response.content)
 return RAW_PATH

def load_raw_dataset(path=None):
 path=Path(path) if path else RAW_PATH
 if not path.exists(): raise FileNotFoundError(f"Dataset not found: {path}")
 df=pd.read_csv(path)
 if df.empty: raise ValueError("Dataset contains no records.")
 return df

def clean_dataset(df):
 out=df.copy()
 lookup={str(c).strip().lower():c for c in out.columns}
 rename={}
 for canonical,aliases in ALIASES.items():
  for alias in aliases:
   if alias.lower() in lookup:
    if lookup[alias.lower()]!=canonical: rename[lookup[alias.lower()]]=canonical
    break
 out=out.rename(columns=rename)
 if "price_inr" not in out.columns: raise ValueError("No recognized INR price column found.")
 out["price_inr"]=pd.to_numeric(out["price_inr"].astype(str).str.replace(r"[^0-9.]","",regex=True).replace("",pd.NA),errors="coerce")
 out=out.dropna(subset=["price_inr"])
 out=out[out["price_inr"]>0].copy()
 out=out.drop_duplicates(subset=["model"] if "model" in out.columns else None)
 out=out.reset_index(drop=True)
 if len(out)<12: raise ValueError(f"Only {len(out)} valid rows remain; at least 12 are required.")
 return out
