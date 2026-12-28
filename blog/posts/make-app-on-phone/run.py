# The app keeps money as paise, whole numbers. Here is why.
expenses = [("Tea", 0.10), ("Toffee", 0.20), ("Bus", 45.50)]

as_rupees = sum(amount for name, amount in expenses[:2])
as_paise = sum(round(amount * 100) for name, amount in expenses[:2])

print("Adding rupees:", as_rupees)
print("Adding paise: ", as_paise, "paise =", as_paise / 100, "rupees")

total = sum(round(amount * 100) for name, amount in expenses)
print()
for name, amount in expenses:
    print(f"{name:8} Rs {amount:8.2f}")
print(f"{'Total':8} Rs {total / 100:8.2f}")
