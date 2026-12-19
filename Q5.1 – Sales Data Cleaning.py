
# Name: Nikhil Kumar
# Roll No: Your Roll Number
# Unit: 5
# Question No: 5.1

import pandas as pd
import numpy as np

# Create sales dataset
data = {
    "Order_ID": [
        101, 102, 103, 104, 105,
        106, 107, 108, 109, 110,
        111, 112, 113, 114, 115,
        115, 102
    ],

    "Date": [
        "2026-12-01", "2026-12-02", "2026-12-03",
        "2026-12-04", "2026-12-05", "2026-12-06",
        "2026-12-07", "2026-12-08", "2026-12-09",
        "2026-12-10", "2026-12-11", "2026-12-12",
        "2026-12-13", "2026-12-14", "2026-12-15",
        "2026-12-15", "2026-12-02"
    ],

    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North", "South", "East",
        "East", "South"
    ],

    "Category": [
        "Electronics", "Clothing", "Food", "Electronics",
        "Clothing", "Food", "Electronics", "Clothing",
        "Food", "Electronics", "Clothing", "Food",
        "Electronics", "Clothing", "Food", "Food",
        "Clothing"
    ],

    "Product": [
        "Laptop", "Shirt", "Rice", "Mobile", "Jeans",
        "Wheat", "Tablet", "Shoes", "Oil", "Headphones",
        "Jacket", "Sugar", "Monitor", "T-Shirt", "Tea",
        "Tea", "Shirt"
    ],

    "Units_Sold": [
        2, 5, 10, 3, np.nan,
        8, 4, 6, 12, 2,
        3, 15, 2, 5, 10,
        10, 5
    ],

    "Unit_Price": [
        50000, 800, 100, 15000, 1200,
        60, np.nan, 1500, 120, 2000,
        2500, 50, 18000, 700, 300,
        300, 800
    ]
}

df = pd.DataFrame(data)

print("===== ORIGINAL SALES DATA =====")
print(df)

# Remove duplicate rows
df = df.drop_duplicates()

# Handle missing values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Convert Date
df["Date"] = pd.to_datetime(df["Date"])

# Series arithmetic
units = df["Units_Sold"]
price = df["Unit_Price"]

df["Total_Sales"] = units * price

print("\n===== CLEANED DATA =====")
print(df)

# Filtering using loc
print("\n===== NORTH REGION SALES =====")
print(df.loc[df["Region"] == "North"])

# Filtering using iloc
print("\n===== FIRST FIVE RECORDS =====")
print(df.iloc[:5])

# Group by Region
print("\n===== REGION SUMMARY =====")

region_summary = df.groupby("Region").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Total_Orders=("Order_ID", "count")
)

print(region_summary)

# Group by Category
print("\n===== CATEGORY SUMMARY =====")

category_summary = df.groupby("Category").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Total_Orders=("Order_ID", "count")
)

print(category_summary)

# Statistical description
print("\n===== STATISTICAL DESCRIPTION =====")
print(df.describe())

# Save cleaned data
df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned data saved to cleaned_sales.csv")
print("Sales Data Analysis Completed!")
