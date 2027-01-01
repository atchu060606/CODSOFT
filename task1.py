"""
Task 1: Retail Sales Analysis
CODSOFT Data Science Internship

Objective:
Analyze retail sales data to find sales patterns by
product category, gender, month, and customer age.
"""

import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the dataset
df = pd.read_csv("retail_sales_dataset.csv")

# 2. Basic data understanding
print("First 5 rows:")
print(df.head())

print("\nDataset information:")
df.info()

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:", df.duplicated().sum())

# 3. Data cleaning
df["Date"] = pd.to_datetime(df["Date"])
df = df.drop_duplicates()
df.to_csv("cleaned_retail_sales.csv", index=False)

# 4. Sales analysis
print("\nSales by Product Category:")
print(df.groupby("Product Category")["Total Amount"].sum())

print("\nSales by Gender:")
print(df.groupby("Gender")["Total Amount"].sum())

print("\nAge summary:")
print(df["Age"].describe())

# 5. Chart 1: Sales by product category
category_sales = df.groupby("Product Category")["Total Amount"].sum()

plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar")
plt.title("Sales by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Amount")
plt.tight_layout()
plt.savefig("category_sales.png")
plt.show()

# 6. Chart 2: Monthly sales trend
df["Month"] = df["Date"].dt.month
monthly_sales = df.groupby("Month")["Total Amount"].sum()

plt.figure(figsize=(8, 5))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Total Amount")
plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.show()

# 7. Chart 3: Customer age distribution
plt.figure(figsize=(8, 5))
plt.hist(df["Age"], bins=10)
plt.title("Customer Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig("age_distribution.png")
plt.show()
