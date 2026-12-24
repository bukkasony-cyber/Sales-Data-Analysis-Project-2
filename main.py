import pandas as pd

# Load dataset
df = pd.read_csv("dataset/sales_data.csv")

print("===== SALES DATA ANALYSIS =====")

# Dataset Information
print("\nDataset Information:")
print(df.info())

# Descriptive Statistics
print("\n===== DESCRIPTIVE STATISTICS =====")

print("Mean Sales:", df["Sales"].mean())
print("Median Sales:", df["Sales"].median())
print("Total Records:", df["Sales"].count())

# Convert OrderDate into datetime
df["OrderDate"] = pd.to_datetime(df["OrderDate"])

# Monthly Sales Analysis
df["Month"] = df["OrderDate"].dt.month

monthly_sales = df.groupby("Month")["Sales"].sum()

print("\n===== MONTHLY SALES =====")
print(monthly_sales)

# Category-wise Sales
category_sales = df.groupby("Category")["Sales"].sum()

print("\n===== CATEGORY-WISE SALES =====")
print(category_sales)

# Highest and Lowest Sales
print("\nHighest Sales:", df["Sales"].max())
print("Lowest Sales:", df["Sales"].min())

# Outlier Analysis using IQR
Q1 = df["Sales"].quantile(0.25)
Q3 = df["Sales"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = df[
    (df["Sales"] < lower_limit) |
    (df["Sales"] > upper_limit)
]

print("\n===== OUTLIER ANALYSIS =====")
print("Number of Outliers:", len(outliers))
print(outliers)

# Save Reports
monthly_sales.to_csv("reports/monthly_sales.csv")
category_sales.to_csv("reports/category_sales.csv")
outliers.to_csv("reports/sales_outliers.csv", index=False)

print("\nAll Reports Saved Successfully!")