#%%
import pandas as pd
import numpy as np

oil = pd.read_csv("../csv/oil.csv", index_col="date", parse_dates=True)

#--- Filling missing values

print(oil.ffill().mean().round(2), oil.bfill().mean().round(2), oil.interpolate().mean())

# oil.loc["2014-12-01":"2014-12-15"].ffill().plot()

oil.head()

# for period in ["D"]:
#  oil.resample(period).mean().plot()

# oil_january = (oil["date"].dt.month == 1).set_index("date")
oil_january = oil[oil.index.month == 4]
oil_january.resample(oil_january).mean().plot()


#%%