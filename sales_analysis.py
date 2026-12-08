import pandas as pd
import matplotlib.pyplot as plt

data = {"product": ["Ragi Laddu", "Murukku", "Health Mix", "Ragi Laddu", "Murukku", "Health Mix"], "qty": [10, 5, 8, 12, 7, 6], "price": [20, 30, 50, 20, 30, 50], "cost": [12, 18, 35, 12, 18, 35]}
df = pd.DataFrame(data)
df["sales"] = df["qty"] * df["price"]
df["profit"] = df["qty"] * (df["price"] - df["cost"])

summary = df.groupby("product")[["sales", "profit"]].sum()
print(summary)
print("Total sales:", df["sales"].sum())
print("Total profit:", df["profit"].sum())
print("Best product:", summary["profit"].idxmax())

summary["profit"].plot(kind="bar")
plt.title("Profit by Product")
plt.show()
