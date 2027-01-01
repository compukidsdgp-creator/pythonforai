import pandas as pd
from look import make_excel
from send import send

sales = pd.read_csv("sales.csv")
sales["Date"] = pd.to_datetime(sales["Date"], format="%d/%m/%Y")
sales["Money"] = sales["Units"] * sales["Price"]

last = sales["Date"].max()
today = sales[sales["Date"] == last]
total = today["Money"].sum()
products = today.groupby("Product")["Money"].sum()
days = sales.groupby("Date")["Money"].sum().tail(7)

text = f"{last:%d %B}: {total:,} rupees, best: {products.idxmax()}"
print(text)
make_excel(days, products, "report.xlsx")
send("report.xlsx", text)
