import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_excel("Sunday market sales analysis.xlsx")
print(df)

print("Total sales:",df["total"].sum())
print("max quantity:",df["quantity"].max())

average_price=df.groupby("item")["price"]
print(average_price.mean())

df.plot(x="item",y="price",kind="line",title="peice per item(line)")
plt.show()

