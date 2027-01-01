"""
CodSoft Data Analytics Internship
Task 2: Exploratory Data Analysis (EDA)
Dataset: Retail Sales Dataset
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# Configuration
# -----------------------------
DATA_FILE = "retail_sales_dataset.csv"
sns.set_theme(style="whitegrid")

def load_dataset(file_path):
    """Load dataset from CSV file."""
    df = pd.read_csv(file_path)
    print("=" * 60)
    print("DATASET LOADED SUCCESSFULLY")
    print("=" * 60)
    print(f"Rows    : {df.shape[0]}")
    print(f"Columns : {df.shape[1]}")
    return df

def basic_information(df):
    """Display basic dataset information."""
    print("\n" + "=" * 60)
    print("BASIC INFORMATION")
    print("=" * 60)
    print(df.info())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Records:", df.duplicated().sum())

def descriptive_statistics(df):
    """Display descriptive statistics."""
    print("\n" + "=" * 60)
    print("DESCRIPTIVE STATISTICS")
    print("=" * 60)
    print(df.describe(include="all").T)

def categorical_analysis(df):
    """Analyse categorical columns."""
    print("\n" + "=" * 60)
    print("CATEGORICAL ANALYSIS")
    print("=" * 60)

    for column in ["Gender", "Product Category"]:
        print(f"\n{column}:")
        print(df[column].value_counts())
        print(df[column].value_counts(normalize=True).mul(100).round(2))

def sales_analysis(df):
    """Analyse sales performance."""
    print("\n" + "=" * 60)
    print("SALES ANALYSIS")
    print("=" * 60)

    category_sales = (
        df.groupby("Product Category")["Total Amount"]
        .agg(["count", "sum", "mean"])
        .sort_values("sum", ascending=False)
    )
    print(category_sales)

    df["Date"] = pd.to_datetime(df["Date"])
    monthly_sales = df.groupby(df["Date"].dt.month)["Total Amount"].sum()
    print("\nMonthly Sales:")
    print(monthly_sales)

def outlier_analysis(df):
    """Detect outliers using IQR method."""
    print("\n" + "=" * 60)
    print("OUTLIER ANALYSIS - TOTAL AMOUNT")
    print("=" * 60)

    q1 = df["Total Amount"].quantile(0.25)
    q3 = df["Total Amount"].quantile(0.75)
    iqr = q3 - q1

    lower_limit = q1 - 1.5 * iqr
    upper_limit = q3 + 1.5 * iqr

    outliers = df[
        (df["Total Amount"] < lower_limit)
        | (df["Total Amount"] > upper_limit)
    ]

    print(f"Q1            : {q1}")
    print(f"Q3            : {q3}")
    print(f"IQR           : {iqr}")
    print(f"Lower Limit   : {lower_limit}")
    print(f"Upper Limit   : {upper_limit}")
    print(f"Outlier Count : {len(outliers)}")

def correlation_analysis(df):
    """Analyse relationships between numerical variables."""
    print("\n" + "=" * 60)
    print("CORRELATION ANALYSIS")
    print("=" * 60)

    numerical_columns = ["Age", "Quantity", "Price per Unit", "Total Amount"]
    print(df[numerical_columns].corr().round(2))

def create_visualizations(df):
    """Create and save EDA visualizations."""

    # Age Distribution
    plt.figure(figsize=(9, 5))
    sns.histplot(df["Age"], bins=20, kde=True)
    plt.title("Customer Age Distribution")
    plt.xlabel("Age")
    plt.ylabel("Number of Customers")
    plt.tight_layout()
    plt.savefig("age_distribution.png", dpi=300)
    plt.close()

    # Outlier Detection
    plt.figure(figsize=(9, 5))
    sns.boxplot(x=df["Total Amount"])
    plt.title("Outlier Detection: Total Amount")
    plt.xlabel("Total Amount")
    plt.tight_layout()
    plt.savefig("total_amount_outliers.png", dpi=300)
    plt.close()

    # Quantity vs Total Amount
    plt.figure(figsize=(9, 5))
    sns.scatterplot(
        x="Quantity",
        y="Total Amount",
        hue="Product Category",
        data=df,
        alpha=0.7,
    )
    plt.title("Quantity vs Total Amount")
    plt.xlabel("Quantity")
    plt.ylabel("Total Amount")
    plt.tight_layout()
    plt.savefig("quantity_vs_total_amount.png", dpi=300)
    plt.close()

    # Correlation Heatmap
    plt.figure(figsize=(8, 6))
    numerical_columns = ["Age", "Quantity", "Price per Unit", "Total Amount"]
    sns.heatmap(df[numerical_columns].corr(), annot=True, cmap="Blues", fmt=".2f")
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.savefig("correlation_heatmap.png", dpi=300)
    plt.close()

    print("\nAll visualizations saved successfully.")

def main():
    df = load_dataset(DATA_FILE)
    basic_information(df)
    descriptive_statistics(df)
    categorical_analysis(df)
    sales_analysis(df)
    outlier_analysis(df)
    correlation_analysis(df)
    create_visualizations(df)

    print("\n" + "=" * 60)
    print("TASK 2: EDA COMPLETED SUCCESSFULLY")
    print("=" * 60)

if __name__ == "__main__":
    main()