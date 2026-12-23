#%%
import numpy as np
import pandas as pd

retail = pd.read_csv("../csv/retail.csv")
# Use sales_transactions.csv !!! ???
retail["date"] = pd.to_datetime(retail["date"])

retail.info(memory_usage="deep")
# retail.groupby(retail["date"].dt.year).agg({"sales": "sum"})

ret = retail.resample("M", on="date")["sales"].sum().head(7)

#--OR---
retail.set_index("date")["sales"].resample("ME").sum()

#%%