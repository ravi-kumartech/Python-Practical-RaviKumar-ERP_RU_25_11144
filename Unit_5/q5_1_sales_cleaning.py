# Name: Ravi Kumar
# Roll Number: ERP_RU_25_11144
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import os
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 20)

# ---------- 1. Create raw data (17 rows: NaN values + 2 duplicate rows) ----------
raw = pd.DataFrame({
    "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010,
                 1011, 1012, 1013, 1014, 1015, 1003, 1008],
    "Date": ["2026-01-05", "2026-01-12", "2026-01-18", "2026-02-02", "2026-02-09",
             "2026-02-14", "2026-03-01", "2026-03-10", "2026-03-15", "2026-04-02",
             "2026-04-11", "2026-04-20", "2026-05-03", "2026-05-17", "2026-05-25",
             "2026-01-18", "2026-03-10"],
    "Region": ["North", "South", "East", "West", "North", "South", np.nan, "West", "North",
               "East", "South", "West", "North", "East", "South", "East", "West"],
    "Category": ["Electronics", "Furniture", "Stationery", "Electronics", "Furniture",
                 "Stationery", "Electronics", np.nan, "Electronics", "Furniture",
                 "Stationery", "Electronics", "Furniture", "Stationery", "Electronics",
                 "Stationery", np.nan],
    "Product": ["Laptop", "Chair", "Notebook", "Phone", "Desk", "Pen Set", "Tablet",
                "Lamp", "Monitor", "Sofa", "Marker", "Headphones", "Bookshelf",
                "Stapler", "Keyboard", "Notebook", "Lamp"],
    "Units_Sold": [5, 12, 150, 8, 4, 200, 6, np.nan, 7, 3, 120, 15, 5, 80, np.nan, 150, np.nan],
    "Unit_Price": [55000, 3500, 60, 28000, 12000, 120, np.nan, 1800, 15000, 40000,
                   45, 3200, 9000, 150, 1500, 60, 1800],
})
print("RAW DATA (", raw.shape, ")\n", raw, sep="")
print("\nMissing values per column:\n", raw.isna().sum(), sep="")
print("\nDuplicate rows:", raw.duplicated().sum())

# ---------- 2. Clean ----------
df = raw.drop_duplicates().copy()
print("\nShape after removing duplicates:", df.shape)
for col in ("Units_Sold", "Unit_Price"):
    df[col] = df[col].fillna(df[col].median())           # numeric -> median
for col in ("Region", "Category"):
    df[col] = df[col].fillna(df[col].mode()[0])           # categorical -> mode
df["Date"] = pd.to_datetime(df["Date"])
print("Missing values after cleaning:", int(df.isna().sum().sum()))

# ---------- 3. Series arithmetic & alignment ----------
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
region_sales = df.groupby("Region")["Total_Sales"].sum()
region_target = pd.Series({"North": 900000, "South": 400000, "East": 700000})  # no 'West'
achievement = (region_sales / region_target * 100).round(1)   # aligned on the index
print("\nRegion sales (Series):\n", region_sales, sep="")
print("\nTarget achievement % (aligned by label; West has no target -> NaN):\n", achievement, sep="")

# ---------- 4. loc / iloc ----------
print("\nloc: high-value orders (Total_Sales > 100000), selected columns")
print(df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Product", "Region", "Total_Sales"]])
print("\niloc: first 3 rows, first 4 columns")
print(df.iloc[:3, :4])

# ---------- 5. Grouped summaries ----------
print("\nSummary by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nSummary by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nSummary by Region & Category (sum of Total_Sales):")
print(df.groupby(["Region", "Category"])["Total_Sales"].agg(["sum", "mean", "count"]))
print("\ndescribe():")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

df.to_csv(os.path.join(BASE, "sales_cleaned.csv"), index=False)
print("\nSaved sales_cleaned.csv")
