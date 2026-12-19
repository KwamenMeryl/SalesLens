import pandas as pd

# loading the file using pd.read_csv, and inspecting head(), shape, info() and isna().sum()
df = pd.read_csv("sales_raw.csv")
print(f"Head: {df.head()}")
print(f"Shape: {df.shape}")
print(f"Information: {df.info()}")
print(f"Sum: {df.isna().sum()}")

#Step 1: Remove duplicates
df = df.drop_duplicates()

#Step 2: Standardize text
df["category"] = df["category"].str.strip().str.lower()

#Step 3: Convert
df["units"] = pd.to_numeric(df["units"], errors="coerce")
df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
df["date"] = pd.to_datetime(df["date"], errors="coerce")



print(df.to_string())