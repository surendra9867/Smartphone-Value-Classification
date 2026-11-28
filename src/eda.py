"""Exploratory data analysis charts for SmartSpec."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from src.data import load_raw_dataset, clean_dataset
from src.features import add_price_category

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"screenshots"/"generated"

def run_eda():
 OUT.mkdir(parents=True,exist_ok=True)
 raw=load_raw_dataset(); clean=add_price_category(clean_dataset(raw))
 # Price distribution
 fig,ax=plt.subplots(figsize=(9,5))
 ax.hist(clean["price_inr"],bins=30)
 ax.set(title="Smartphone Price Distribution",xlabel="Price (INR)",ylabel="Number of phones")
 fig.tight_layout(); fig.savefig(OUT/"price_distribution.png",dpi=160); plt.close(fig)
 # Category counts
 fig,ax=plt.subplots(figsize=(8,5))
 clean["price_category"].value_counts().reindex(["Budget","Mid-range","Upper-mid-range","Premium"]).plot(kind="bar",ax=ax)
 ax.set(title="Smartphone Price Category Counts",xlabel="Price category",ylabel="Number of phones")
 fig.tight_layout(); fig.savefig(OUT/"price_categories.png",dpi=160); plt.close(fig)
 # RAM against price
 if "ram_gb" in clean.columns:
  fig,ax=plt.subplots(figsize=(8,5))
  ax.scatter(clean["ram_gb"],clean["price_inr"],alpha=.65)
  ax.set(title="RAM vs Smartphone Price",xlabel="RAM (GB)",ylabel="Price (INR)")
  fig.tight_layout(); fig.savefig(OUT/"ram_vs_price.png",dpi=160); plt.close(fig)
 # Brand counts
 if "brand" in clean.columns:
  top=clean["brand"].value_counts().head(12)
  fig,ax=plt.subplots(figsize=(10,5)); top.plot(kind="bar",ax=ax)
  ax.set(title="Top Smartphone Brands in Dataset",xlabel="Brand",ylabel="Number of phones")
  fig.tight_layout(); fig.savefig(OUT/"top_brands.png",dpi=160); plt.close(fig)
 print(f"EDA charts saved in {OUT}")

if __name__=="__main__": run_eda()
