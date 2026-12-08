
import pandas as pd

# Load the fashion reviews dataset
df = pd.read_csv(r"C:\Users\cheta\OneDrive\Desktop\fashion tech projects\data\Womens Clothing E-Commerce Reviews.csv")

# Display the first 5 rows
print(df.head())

# Display the number of rows and columns
print("Dataset shape:", df.shape)

# Display all column names
print("\nColumn names:")
print(df.columns)

# Display information about the dataset
print("\nDataset information:")
df.info()

# Display statistical summary
print("\nStatistical summary:")
print(df.describe())

# Count missing values in each column
print("\nMissing values:")
print(df.isnull().sum())

# Calculate missing value percentage
missing_percentage = (df.isnull().sum() / len(df)) * 100

print("\nMissing value percentage:")
print(missing_percentage.round(2))

# Remove rows where Review Text is missing
df = df.dropna(subset=["Review Text"])

print("Shape after removing missing reviews:", df.shape)

# Fill missing titles with empty text
df["Title"] = df["Title"].fillna("")

print("Missing titles after cleaning:")
print(df["Title"].isnull().sum())

# Fill missing category information
category_columns = [
    "Division Name",
    "Department Name",
    "Class Name"
]

for column in category_columns:
    df[column] = df[column].fillna("Unknown")

print("Missing category values:")
print(df[category_columns].isnull().sum())

# Remove rows with missing ratings
df = df.dropna(subset=["Rating"])

print("Missing ratings:", df["Rating"].isnull().sum())

# Count duplicate rows
duplicate_count = df.duplicated().sum()

print("Number of duplicate rows:", duplicate_count)

# Remove duplicate rows
df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)

print(df.columns.tolist())

print(df["Unnamed: 0"].head())

# Remove an unnecessary index column if it exists
if "Unnamed: 0" in df.columns:
    df = df.drop(columns=["Unnamed: 0"])

print("Columns after removing unnecessary index:")
print(df.columns.tolist())

# Check data types
print(df.dtypes)

# Check rating values
print("\nRating values:")
print(df["Rating"].value_counts().sort_index())

# Check customer age range
print("\nAge range:")
print(df["Age"].min(), df["Age"].max())

# Check recommendation values
print("\nRecommendation values:")
print(df["Recommended IND"].value_counts())

# Keep only valid ratings
df = df[df["Rating"].between(1, 5)]

# Keep only valid recommendation values
df = df[df["Recommended IND"].isin([0, 1])]

# Keep only positive ages
df = df[df["Age"] > 0]

print("Shape after validation:", df.shape)

# Save cleaned dataset
output_path = "outputs/fashion_reviews_cleaned.csv"
import os

os.makedirs("outputs", exist_ok=True)

df.to_csv(output_path, index=False)

print("Cleaned dataset saved successfully!")

import os

os.makedirs("outputs", exist_ok=True)
df.to_csv("outputs/cleaned_fashion_reviews.csv", index=False)
print("Cleaned dataset saved successfully!")
print("Final shape:", df.shape)

