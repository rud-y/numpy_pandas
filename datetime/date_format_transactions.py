#%%
import numpy as np
import pandas as pd

transactions = pd.read_csv("../csv/transactions.csv")

transactions["date"] = pd.to_datetime(transactions["date"])
transactions.info(memory_usage="deep")

transactions = transactions.assign(year=transactions["date"].dt.year, month=transactions["date"].dt.month, day=transactions["date"].dt.day)

transactions["time_to_the_latest_date"] = transactions["date"].max() - transactions["date"]
# transactions.head()

#--- True date in data was 3 weeks after 2017-08-15
#--- Add 3 weeks to the time_to_the_latest_date?
#--- Calc weeks_to_latest_date ( div by 7 )

print(" >>> Transactions after adding >time_to_the_latest_date< and >weeks_to_the_latest_date< columns::")
print(transactions.assign(time_to_the_latest_date=pd.to_timedelta(30, unit="D") +  transactions["time_to_the_latest_date"], weeks_to_the_latest_date=(lambda x: x["time_to_the_latest_date"].dt.days / 7)).head())


tz_naive = pd.date_range('2018-03-01 09:00', periods=3)

# print(transactions["time_to_the_latest_date"].dt.tz_localize("1/1/2015"))

print("=== === === ===")
transactions.info(memory_usage="deep")

transactions_47_store = transactions.loc[transactions["store_nbr"]==47, ["date","transactions"]].set_index("date")


#--- Plot transactions 90 day moving average for store 47 !!!
(transactions_47_store.assign(trans_rolling_avg_90=transactions_47_store.rolling(90).mean()).drop(columns=["transactions"]).plot())
# transactions_47_store.plot()

#%%