#%%
import numpy as np
import pandas as pd

retail = pd.read_csv("../csv/retail.csv")
retail.info(memory_usage="deep")

retail["date"] = retail["date"].astype("datetime64[ns]")

#--- Simple converting object dtype to datetime saves around 60MB of memory
retail.assign(date=pd.to_datetime(retail["date"], errors="coerce", infer_datetime_format=True)).info(memory_usage="deep")


retail = retail.assign(year=retail["date"].dt.year, month=retail["date"].dt.month, day=retail["date"].dt.day)

#--- .strftime()
retail["date"].dt.strftime("%d/%m/%Y")
retail.head()

#--- Assign birthday
retail = retail.assign(birthday=pd.to_datetime("1980-01-01"))

#--- to_timedelta
retail = retail.assign(age=(retail["date"] - retail["birthday"]).dt.days / 365.25)
                       
retail = retail.assign(retirement_date=retail["date"] + (pd.to_timedelta(365.25, unit="D") * 20))

retail.head()

#--- Example Timestamp
rng = pd.date_range(pd.Timestamp("2018-03-10 09:00"), periods=3, freq="s")
rng.strftime("%B %d, %Y, %r")



#--------------------
#--------------------
#--------------------

# Load the dataset with the 'Date' column parsed as datetime
# crypto = pd.read_excel("../csv/python_cryptocurrency_BTC.xlsx")


#%%