import pandas as pd
import numpy as np
import time

# 1. Load retail sales dataset
url = "https://raw.githubusercontent.com/mikemooreviz/superstore/master/superstore.csv"

df = pd.read_csv(url)

print("\n--- FIRST 5 RECORDS ---")
print(df.head())

# 2. Inspect dataset structure
print("\n--- DATASET SHAPE ---")
print(df.shape)

print("\n--- DATASET INFORMATION ---")
df.info()

print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

print("\n--- STATISTICAL SUMMARY ---")
print(df.describe())

# 3. Check missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 4. Check duplicates
print("\n--- DUPLICATE RECORDS ---")
print(df.duplicated().sum())

# 5. Correct data types
numeric_columns = ["Sales", "Quantity", "Discount", "Profit"]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

if "Order Date" in df.columns:
    df["Order Date"] = pd.to_datetime(
        df["Order Date"], errors="coerce"
    )

if "Ship Date" in df.columns:
    df["Ship Date"] = pd.to_datetime(
        df["Ship Date"], errors="coerce"
    )

# 6. Handle missing values
for col in numeric_columns:
    df[col] = df[col].fillna(df[col].median())

for col in df.select_dtypes(include="object").columns:
    if df[col].isnull().any():
        mode = df[col].mode()
        if not mode.empty:
            df[col] = df[col].fillna(mode[0])

# 7. Remove duplicate records
df = df.drop_duplicates()

print("\n--- CLEANED DATA ---")
print(df.head())

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nDuplicates after cleaning:")
print(df.duplicated().sum())

# 8. Filter records
print("\n--- SALES GREATER THAN 500 ---")
filtered = df[df["Sales"] > 500]
print(filtered.head(10))

# 9. Sort records
print("\n--- TOP 10 SALES ---")
sorted_data = df.sort_values(
    by="Sales", ascending=False
)
print(sorted_data.head(10))

# 10. Group by category
print("\n--- CATEGORY-WISE SALES ---")
category_sales = df.groupby("Category")["Sales"].sum()
print(category_sales)

# 11. Aggregate data
print("\n--- CATEGORY-WISE AGGREGATION ---")
result = df.groupby("Category").agg({
    "Sales": ["sum", "mean"],
    "Profit": "sum",
    "Quantity": "sum"
})
print(result)

# 12. Region-wise sales
print("\n--- REGION-WISE SALES ---")
region_sales = df.groupby("Region")["Sales"].sum()
print(region_sales)

# 13. NumPy vectorised calculation
sales = df["Sales"].to_numpy()

start = time.perf_counter()
numpy_total = np.sum(sales)
numpy_time = time.perf_counter() - start

# 14. Python loop calculation
start = time.perf_counter()

loop_total = 0

for value in sales:
    loop_total += value

loop_time = time.perf_counter() - start

# 15. Compare results
print("\n--- NUMPY VS PYTHON LOOP ---")

print("NumPy Total Sales:", numpy_total)
print("Python Loop Total Sales:", loop_total)

print("NumPy Execution Time:", numpy_time)
print("Python Loop Execution Time:", loop_time)

print("Both results are equal:",
      np.isclose(numpy_total, loop_total))

# 16. Save cleaned dataset
df.to_csv("cleaned_retail_sales.csv", index=False)

print("\nCleaned dataset saved successfully!")
print("LAB 2 COMPLETED SUCCESSFULLY")