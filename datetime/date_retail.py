#%%
import numpy as np
import pandas as pd
from datetime import datetime

retail = pd.read_csv("../csv/retail.csv", parse_dates=["date"])



aggr_retail = retail.groupby(['date']).agg({'sales': 'sum'}).round().iloc[1:10]

#--- diff() Difference between row values in order
print(aggr_retail.tail())
aggr_retail.diff().tail()


#--- shift() Shifting row value forward down the rows
aggr_retail = aggr_retail.assign(daily_change=aggr_retail['sales'].diff())
aggr_retail.head()

#---Percentile increase / decrease of sales
aggr_retail = aggr_retail.assign(percentage_change=aggr_retail["sales"].diff() / aggr_retail["sales"].shift() * 100)
aggr_retail.tail()


# Both methods calculate difference btw the current row and the previous one
# dates.diff() === dates = dates.shift(1)
 # dates.diff(2) -> compares two previous rows


# -------------------
retail["date"] = pd.to_datetime(retail["date"], errors="coerce")
retail_daily = retail.set_index("date").loc[:, "sales"].resample("D").sum().round(2)

retail_daily

df_col = pd.DataFrame({
 "date": pd.to_datetime(["2026-12-24", "2025-12-24", "2024-12-24"]),
 "price": [100, 90, 75],
})
print(df_col["date"].dt.year)

# 2. "date" is a DatetimeIndex (the row labels) -> use .index.month
df_idx = df_col.set_index("date")

# df_idx[df_idx.index.year == datetime.now().year]

for yr in df_idx.index:
 if yr.year == datetime.now().year:
  print(f"Current year >>> {yr.year}")
 else:
  print(yr.year)



#%%