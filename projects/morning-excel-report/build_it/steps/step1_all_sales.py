import pandas as pd

sales = pd.read_csv("sales.csv")
sales["Money"] = sales["Units"] * sales["Price"]
total = sales["Money"].sum()

print(f"All days: {total:,} rupees")
