"""Price labels and safe model-feature selection."""
import pandas as pd
NUMERIC_CANDIDATES=[
 "rating_score","core_count","clock_speed_ghz","ram_gb","storage_gb",
 "display_inches","res_width_px","res_height_px","refresh_rate_hz",
 "battery_mah","charging_watt","rear_camera_count","front_camera_count",
 "rear_camera_main_mp","front_camera_main_mp","has_5g","has_vo5g",
 "has_volte","has_nfc","has_ir_blaster","fast_charging","memory_card_supported",
]
CATEGORICAL_CANDIDATES=["brand","processor_brand","processor_name","os_name","memory_card_type"]

def add_price_category(df):
 out=df.copy()
 out["price_category"]=pd.cut(out["price_inr"],bins=[0,10000,20000,40000,float("inf")],
  labels=["Budget","Mid-range","Upper-mid-range","Premium"],include_lowest=True,right=True)
 return out.dropna(subset=["price_category"]).copy()

def select_features(df):
 numeric=[c for c in NUMERIC_CANDIDATES if c in df.columns]
 categorical=[c for c in CATEGORICAL_CANDIDATES if c in df.columns]
 if not numeric and not categorical: raise ValueError("No supported specification columns found; inspect the dataset schema.")
 X=df[numeric+categorical].copy()
 for c in numeric: X[c]=pd.to_numeric(X[c],errors="coerce")
 for c in categorical: X[c]=X[c].astype("string").replace({"":pd.NA,"nan":pd.NA,"None":pd.NA})
 return X,numeric,categorical
