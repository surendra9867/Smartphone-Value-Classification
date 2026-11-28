"""Streamlit smartphone price-category prediction interface."""
from pathlib import Path
import json,joblib,pandas as pd,streamlit as st
ROOT=Path(__file__).resolve().parent
st.set_page_config(page_title="SmartSpec",page_icon="📱",layout="wide")
st.title("📱 SmartSpec")
st.subheader("ML-Based Smartphone Price Category Classification")
st.write("Enter smartphone specifications to estimate its Indian-market price segment.")
st.info("This predicts a broad category, not an exact retail price. Actual prices vary by seller, offer, date, condition and variant.")
model_path=ROOT/"models"/"best_model.joblib"; meta_path=ROOT/"models"/"metadata.json"
if not model_path.exists() or not meta_path.exists():
 st.warning("Train the model first: run python train.py in the project folder."); st.stop()
model=joblib.load(model_path); meta=json.loads(meta_path.read_text(encoding="utf-8"))
st.caption(f"Selected model: {meta['best_model']} | Training records: {meta['dataset_rows']}")
with st.form("specifications"):
 values={}; cols=st.columns(2)
 for i,f in enumerate(meta["numeric_features"]):
  with cols[i%2]: values[f]=st.number_input(f.replace("_"," ").title(),min_value=0.0,value=float(meta["defaults"].get(f,0.0)),step=1.0)
 for i,f in enumerate(meta["categorical_features"]):
  opts=meta.get("choices",{}).get(f,[]); default=str(meta["defaults"].get(f,"Unknown"))
  if default not in opts: opts=[default]+opts
  if not opts: opts=[default]
  with cols[i%2]: values[f]=st.selectbox(f.replace("_"," ").title(),opts,index=opts.index(default))
 submitted=st.form_submit_button("Predict price category",type="primary")
if submitted:
 sample=pd.DataFrame([values],columns=meta["features"]); prediction=str(model.predict(sample)[0])
 st.success(f"Predicted category: {prediction}")
 st.write("Indicative price band: "+meta["price_bands"].get(prediction,"See project price bands"))
 if hasattr(model,"predict_proba"):
  probs=model.predict_proba(sample)[0]
  st.markdown("### Model probability estimates")
  st.bar_chart(pd.DataFrame({"Probability":probs},index=model.classes_))
