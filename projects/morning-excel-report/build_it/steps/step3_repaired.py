import pandas as pd

sales = pd.read_csv("sales.csv")
sales["Date"] = pd.to_datetime(sales["Date"], format="%d/%m/%Y")
sales["Money"] = sales["Units"] * sales["Price"]

last = sales["Date"].max()
today = sales[sales["Date"] == last]
total = today["Money"].sum()

text = f"{last:%d %B}: {total:,} rupees"
print(text)
