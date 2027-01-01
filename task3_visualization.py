import glob
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

csv_files = glob.glob("cleaned_retail_sales*.csv")
df = pd.read_csv(csv_files[0])
print("Dataset:", csv_files[0])
print(df.head())

# 1. Bar Chart - Sales by Product Category
category_sales = df.groupby("Product Category")["Total Amount"].sum()
plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar", color="steelblue")
plt.title("Total Sales by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Amount")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("task3_category_sales.png")
plt.close()

# 2. Pie Chart - Customers by Gender
plt.figure(figsize=(6, 6))
df["Gender"].value_counts().plot(kind="pie", autopct="%1.1f%%", startangle=90)
plt.title("Customers by Gender")
plt.ylabel("")
plt.tight_layout()
plt.savefig("task3_gender_pie.png")
plt.close()

# 3. Line Chart - Monthly Sales Trend
df["Date"] = pd.to_datetime(df["Date"])
monthly_sales = df.groupby(df["Date"].dt.to_period("M"))["Total Amount"].sum()
monthly_sales.index = monthly_sales.index.astype(str)
plt.figure(figsize=(10, 5))
monthly_sales.plot(kind="line", marker="o", color="green")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Amount")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("task3_monthly_sales.png")
plt.close()

# 4. Histogram - Age Distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["Age"], bins=15, kde=True, color="purple")
plt.title("Customer Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig("task3_age_histogram.png")
plt.close()

# 5. Scatter Plot - Quantity vs Total Amount
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Quantity", y="Total Amount", hue="Product Category")
plt.title("Quantity vs Total Amount")
plt.xlabel("Quantity")
plt.ylabel("Total Amount")
plt.tight_layout()
plt.savefig("task3_quantity_scatter.png")
plt.close()

print("Task 3 completed. 5 charts created successfully!")