#%%
import numpy as np
import pandas as pd

retail = pd.read_csv("../csv/retail.csv")

aggr_retail = retail.groupby(['date']).agg({'sales': 'sum'}).round().iloc[1:10]
aggr_retail = aggr_retail.assign(compare_yesterday=aggr_retail['sales'] - aggr_retail['sales'].shift(1))

aggr_retail.head()


#%%