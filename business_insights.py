import pandas as pd
from pathlib import Path

# Load cleaned dataset
project_folder = Path(__file__).parent
file_path = project_folder / "outputs" / "cleaned_fashion_reviews.csv"

df = pd.read_csv(file_path)

# Basic calculations
print("\n========== FASHION RETAIL BUSINESS INSIGHTS ==========\n")

print("1. PRODUCT CATEGORIES WITH MOST REVIEWS")

category_reviews = (
    df.groupby("Class Name")
    .size()
    .sort_values(ascending=False)
)

print(category_reviews.head(5))

print("\n2. PRODUCT CATEGORIES WITH LOWEST AVERAGE RATINGS")

category_ratings = (
    df.groupby("Class Name")["Rating"]
    .agg(["mean", "count"])
)

# Exclude categories with fewer than 30 reviews
reliable_ratings = category_ratings[
    category_ratings["count"] >= 30
]

print(
    reliable_ratings.sort_values("mean").head(5)
)

print("\n3. PRODUCT CATEGORIES WITH HIGHEST AVERAGE RATINGS")

print(
    reliable_ratings.sort_values(
        "mean", ascending=False
    ).head(5)
)

print("\n4. RECOMMENDATION RATE BY CATEGORY")

recommendation = (
    df.groupby("Class Name")["Recommended IND"]
    .mean()
    .mul(100)
    .sort_values()
)

print(recommendation.head(5))

print("\n5. MOST FREQUENTLY MENTIONED REVIEW TOPICS")

review_text = df["Review Text"].fillna("").str.lower()

keywords = {
    "Fit": r"\bfit|fitting|fitted\b",
    "Size": r"\bsize|sizing\b",
    "Quality": r"\bquality\b",
    "Fabric": r"\bfabric|material\b",
    "Length": r"\blength|long|short\b",
    "Color": r"\bcolor|colour\b",
    "Comfort": r"\bcomfort|comfortable\b"
}

for topic, pattern in keywords.items():
    count = review_text.str.contains(
        pattern,
        regex=True,
        na=False
    ).sum()

    percentage = count / len(df) * 100

    print(
        f"{topic}: {count} mentions ({percentage:.2f}% of reviews)"
    )

print("\n========== ANALYSIS COMPLETE ==========\n")
