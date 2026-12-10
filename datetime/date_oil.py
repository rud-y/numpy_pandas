#%%
import pandas as pd
import numpy as np

oil = pd.read_csv("../csv/oil.csv", index_col="date", parse_dates=True)

oil.index.dtype
oil.mean()

#--- Filling missing values
print(oil.ffill().mean().round(2), oil.bfill().mean(), oil.interpolate().mean())

oil.loc["2014-12-01":"2014-12-15"].ffill().plot()
#%%