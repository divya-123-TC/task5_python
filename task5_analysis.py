import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------
# 1️⃣ LOAD CSV FILE
# ------------------------------
df = pd.read_csv("sales.csv")

# Create a new column "Total" = Units × Price
df["Total"] = df["Units"] * df["Price"]

print("\n===== SALES DATA =====")
print(df)


# ------------------------------
# 2️⃣ SALES BY PRODUCT
# ------------------------------
sales_by_product = df.groupby("Product")["Total"].sum()

print("\n===== SALES BY PRODUCT =====")
print(sales_by_product)

# Plot bar chart
plt.figure(figsize=(8, 5))
sales_by_product.plot(kind="bar", color="skyblue")
plt.title("Total Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales Amount")
plt.tight_layout()
plt.savefig("sales_by_product.png")   # saves chart
plt.show()


# ------------------------------
# 3️⃣ SALES BY DATE
# ------------------------------
sales_by_date = df.groupby("Date")["Total"].sum()

print("\n===== SALES BY DATE =====")
print(sales_by_date)

# Plot line chart
plt.figure(figsize=(8, 5))
sales_by_date.plot(kind="line", marker="o")
plt.title("Sales Over Time")
plt.xlabel("Date")
plt.ylabel("Sales Amount")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("sales_over_time.png")   # saves chart
plt.show()