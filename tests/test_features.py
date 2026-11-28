import unittest
import pandas as pd
from src.features import add_price_category,select_features

class FeatureTests(unittest.TestCase):
 def test_price_bands(self):
  df=pd.DataFrame({"price_inr":[8000,15000,30000,50000]})
  got=add_price_category(df)["price_category"].astype(str).tolist()
  self.assertEqual(got,["Budget","Mid-range","Upper-mid-range","Premium"])
 def test_price_not_a_feature(self):
  df=pd.DataFrame({"price_inr":[8000,15000],"ram_gb":[4,8],"brand":["A","B"]})
  X,_,_=select_features(df)
  self.assertNotIn("price_inr",X.columns)
  self.assertNotIn("model",X.columns)

if __name__=="__main__": unittest.main()
