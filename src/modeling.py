"""Train and compare leakage-safe classification pipelines."""
from pathlib import Path
import json,joblib,pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score,classification_report,confusion_matrix
from src.features import select_features
ROOT=Path(__file__).resolve().parents[1]
MODEL_DIR=ROOT/"models"
REPORT_DIR=ROOT/"reports"/"generated"

def preprocessor(nums,cats,scale=False):
 parts=[]
 if nums:
  steps=[("imputer",SimpleImputer(strategy="median"))]
  if scale: steps.append(("scaler",StandardScaler()))
  parts.append(("numeric",Pipeline(steps),nums))
 if cats:
  parts.append(("categorical",Pipeline([("imputer",SimpleImputer(strategy="most_frequent")),("onehot",OneHotEncoder(handle_unknown="ignore"))]),cats))
 return ColumnTransformer(parts,remainder="drop")

def train_and_evaluate(df):
 MODEL_DIR.mkdir(parents=True,exist_ok=True); REPORT_DIR.mkdir(parents=True,exist_ok=True)
 X,nums,cats=select_features(df); y=df["price_category"].astype(str)
 counts=y.value_counts()
 if len(counts)<2: raise ValueError("Only one target class exists; review price thresholds.")
 stratify=y if counts.min()>=2 else None
 Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42,stratify=stratify)
 candidates={
  "Logistic Regression":LogisticRegression(max_iter=3000,class_weight="balanced"),
  "Decision Tree":DecisionTreeClassifier(max_depth=8,min_samples_leaf=2,class_weight="balanced",random_state=42),
  "Random Forest":RandomForestClassifier(n_estimators=300,min_samples_leaf=2,class_weight="balanced_subsample",random_state=42,n_jobs=-1),
 }
 results=[]; fitted={}
 for name,est in candidates.items():
  pipe=Pipeline([("preprocessor",preprocessor(nums,cats,scale=name=="Logistic Regression")),("classifier",est)])
  pipe.fit(Xtr,ytr); pred=pipe.predict(Xte)
  results.append({"model":name,"accuracy":accuracy_score(yte,pred),
   "precision_weighted":precision_score(yte,pred,average="weighted",zero_division=0),
   "recall_weighted":recall_score(yte,pred,average="weighted",zero_division=0),
   "f1_weighted":f1_score(yte,pred,average="weighted",zero_division=0)})
  fitted[name]=(pipe,pred)
 scores=pd.DataFrame(results).sort_values(["f1_weighted","accuracy"],ascending=False)
 best=str(scores.iloc[0]["model"]); pipe,pred=fitted[best]
 joblib.dump(pipe,MODEL_DIR/"best_model.joblib")
 meta={"best_model":best,"features":X.columns.tolist(),"numeric_features":nums,"categorical_features":cats,
  "defaults":{},"choices":{},"classes":[str(c) for c in pipe.classes_],"dataset_rows":len(df),
  "price_bands":{"Budget":"Up to ₹10,000","Mid-range":"₹10,001–₹20,000","Upper-mid-range":"₹20,001–₹40,000","Premium":"Above ₹40,000"}}
 for c in nums:
  v=pd.to_numeric(X[c],errors="coerce").dropna(); meta["defaults"][c]=float(v.median()) if len(v) else 0.0
 for c in cats:
  v=X[c].dropna().astype(str); meta["defaults"][c]=v.mode().iloc[0] if len(v) else "Unknown"; meta["choices"][c]=sorted(v.unique().tolist())[:100]
 (MODEL_DIR/"metadata.json").write_text(json.dumps(meta,indent=2),encoding="utf-8")
 report={"dataset_rows":len(df),"train_rows":len(Xtr),"test_rows":len(Xte),
  "class_distribution":{str(k):int(v) for k,v in y.value_counts().items()},"best_model":best,
  "models":scores.to_dict(orient="records"),"classification_report":classification_report(yte,pred,zero_division=0,output_dict=True),
  "confusion_matrix":confusion_matrix(yte,pred,labels=pipe.classes_).tolist(),"class_labels":[str(c) for c in pipe.classes_],
  "features_used":X.columns.tolist(),"note":"Single hold-out evaluation; not a guarantee of future performance."}
 (REPORT_DIR/"evaluation.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
 scores.to_csv(REPORT_DIR/"model_comparison.csv",index=False)
 return scores,best
