#%%
import numpy as np
import pandas as pd

#--- Example using converters for clear readability 
# missing = lambda x: x if x not in ["MISSING","."] else 0
# currency = lambda x: f"£{x}.00"

# pd.read_csv("./monthly_sales.csv", converters={"Sales": missing, "Sales.1": currency})

columns=["Date", "Oil_Price"]
oil = pd.read_csv("../csv/oil.csv",
                  header=0,
                  names=columns,
                  parse_dates=["Date"],
                  infer_datetime_format=True,
                  index_col="Date",
                  skiprows=1,
                  na_values=[".", "MISSING"]
                  # use_cols=["Date", "Oil_Prices"]
                  # dtype={"index": "Int16"}
                  )


games = pd.concat(pd.read_excel("../csv/premier_league_games_full.xlsx", sheet_name=None), ignore_index=True)
games.head()


#%%