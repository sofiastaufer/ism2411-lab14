# Question 1: It is confusing to replace data points because 
# I am confused on how to replace missing ones when I dont know
# what the missing values are.
# Question 2: My comments explain why I made each decision to 
# clean the data such as keeping negative values and removing dates
# which seem to be invalid 
# Question 3: I was surprised by the quantity 9999 being a placeholder
# for missing values, since it is a very high number which doesnt relate
# to other values in the dataset. 


# Exercise 1: Inspect
import pandas as pd
df = pd.read_csv("data/messy_sales.csv")

print(df.info())
print(df.isnull().sum())
# customer ID has 362 missing values
# Quantity Sold has 94 missing values
# unit price is str instead of float

# Exercise 2: Standardize
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())

# Exercise 3: Handle Missing Values
print("Before:", df.shape)
# drop rows that dont have essential information like order_id and order_date
df = df.dropna(subset=["order_id", "order_date"])
# fill missing customer_id
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

print("After:", df.shape)
print(df.isnull().sum())

# Exercise 4: Convert Data Types
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("Invalid dates:", df["order_date"].isna().sum())

# Drop rows with invalid dates
df = df.dropna(subset=["order_date"])
df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False).str.replace(",", "", regex=False).astype(float)
df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["quantity_sold"] * df["unit_price"]).round(2)

print(df.dtypes)

# Exercise 5: Check for Duplicates
print("Duplicates:", df.duplicated().sum())
df = df.drop_duplicates()
print("Shape after dropping duplicates:", df.shape)

# Exercise 6: Describe
print(df.describe())

# Negative revenue values indicate returns or refunds. We can filter them out if we want to analyze only positive sales.
# high revenue comes from 9999 quantity
# quantity 9999 is a placeholder for missing rows
# keep negative revenue values for analysis of returns/refunds since the data points are real

df = df[df["quantity_sold"] != 9999]
print(df.shape)

# Exercise 7: Save Cleaned Data
df.to_csv("data/cleaned_sales.csv", index=False)

df_check = pd.read_csv("data/cleaned_sales.csv")
print(df_check.info())

df_check = pd.read_csv("data/cleaned_sales.csv", parse_dates=["order_date"])
print(df_check.info())
