import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"]) # add in parson

print(df.head()) # top 5 rows

print(df.groupby("region")["revenue"].sum().reset_index())

print(df.groupby("product_category")["revenue"].sum().reset_index()) #groupby product category and sum revenue

df["month"] = df["order_date"].dt.month 

print(df["month"])

# "count" counts non-blank values

by_region = df.groupby("region").agg({
    "revenue": "sum",
    "order_id": "count"
}).reset_index()

by_region["aov"] = by_region["revenue"] / by_region["order_id"]

print(by_region.sort_values("aov", ascending=False))

# South had the most orders with 1,465
# North had the highest average order value at $454.00

by_region = df.groupby("region")["revenue"].sum().reset_index().sort_values("revenue", ascending=False)

monthly = df.groupby("month")["revenue"].sum().reset_index()

print(monthly.sort_values("revenue", ascending=False))
print("Average monthly revenue:", monthly["revenue"].mean())


# Q1 - Revenue by region

plt.figure(figsize=(10, 5))
sns.barplot(data=by_region, x="region", y="revenue")

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")

plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

# seaborn uses a different default style than matplotlib


# Q2 - Monthly revenue trend

plt.figure(figsize=(10, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o")

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))

plt.savefig("charts/q2_monthly_trend.png")
plt.show()

# December had the highest revenue at $199,684.11 which was 26.48% above the average monthly revenue

# Q3 - Order size distribution

plt.figure(figsize=(10, 5))
plt.hist(df["revenue"], bins=20, color="steelblue")

plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")

plt.savefig("charts/q3_order_distribution.png")
plt.show()

print("Median order size:", df["revenue"].median())
print("Mean order size:", df["revenue"].mean())


# The distribution is right-skewed. A few large orders increase the mean
# The median is more useful for understanding a typical order size


# Q4 - Revenue by product category

# A bar chart makes it easy to compare revenue across different categories

by_category = df.groupby("product_category")["revenue"].sum().reset_index()

plt.figure(figsize=(10, 5))
plt.bar(by_category["product_category"], by_category["revenue"])

plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")

plt.savefig("charts/q4_custom.png")
plt.show()

