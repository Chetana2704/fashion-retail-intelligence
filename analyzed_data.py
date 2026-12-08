
import pandas as pd
from pathlib import Path

# Find the main project folder
project_folder = Path(__file__).parent

# Location of cleaned dataset
input_path = project_folder / "outputs" / "fashion_reviews_cleaned.csv"

# Load cleaned data
df = pd.read_csv(input_path)

# Display basic information
print("Dataset loaded successfully!")
print("Number of rows and columns:", df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())

# Count reviews for each clothing category
category_reviews = df["Class Name"].value_counts()

print("\nMost reviewed clothing categories:")
print(category_reviews.head(10))

category_reviews.to_csv(
    project_folder / "outputs" / "most_reviewed_categories.csv"
)

# Calculate average rating for each clothing category
category_rating = df.groupby("Class Name").agg(
    Average_Rating=("Rating", "mean"),
    Total_Reviews=("Rating", "count")
)

# Round average rating to 2 decimal places
category_rating["Average_Rating"] = (
    category_rating["Average_Rating"].round(2)
)

# Display categories with highest average rating
category_rating = category_rating.sort_values(
    by="Average_Rating",
    ascending=False
)

print("\nAverage rating by clothing category:")
print(category_rating)

category_rating.to_csv(
    project_folder / "outputs" / "average_rating_by_category.csv"
)

# Keywords related to common fashion review issues

issue_keywords = {
    "Fit Issues": [
        "fit",
        "fitting",
        "too tight",
        "too loose",
        "runs small",
        "runs large"
    ],

    "Size Issues": [
        "size",
        "sizing",
        "small",
        "large",
        "sized up",
        "sized down"
    ],

    "Quality Issues": [
        "quality",
        "poor quality",
        "cheap",
        "damaged",
        "stitching",
        "seams"
    ],

    "Fabric Issues": [
        "fabric",
        "material",
        "thin",
        "thick",
        "scratchy",
        "rough"
    ],

    "Length Issues": [
        "length",
        "too long",
        "too short",
        "shorter",
        "longer"
    ],

    "Color Issues": [
        "color",
        "colour",
        "different shade",
        "faded",
        "see through"
    ],

    "Comfort Issues": [
        "uncomfortable",
        "comfort",
        "itchy",
        "tight",
        "itch"
    ]
}

# Store issue counts
issue_counts = {}

# Check each issue category
for issue, keywords in issue_keywords.items():

    # Combine keywords into a search pattern
    pattern = "|".join(keywords)

    # Count reviews containing these keywords
    count = df["Review Text"].str.contains(
        pattern,
        case=False,
        regex=True,
        na=False
    ).sum()

    # Store the count
    issue_counts[issue] = count

# Convert dictionary into a DataFrame
issue_analysis = pd.DataFrame(
    list(issue_counts.items()),
    columns=["Issue", "Reviews_Mentioning_Issue"]
)

# Sort from highest to lowest
issue_analysis = issue_analysis.sort_values(
    by="Reviews_Mentioning_Issue",
    ascending=False
)

print("\nCommon Customer Review Issues:")
print(issue_analysis)

# Save issue analysis
issue_analysis.to_csv(
    project_folder / "outputs" / "common_review_issues.csv",
    index=False
)

print("\nReview issue analysis saved successfully!")

# Calculate recommendation percentage by clothing category

recommendation = df.groupby("Class Name").agg(
    Total_Reviews=("Recommended IND", "count"),
    Recommended_Count=("Recommended IND", "sum"),
    Recommendation_Percentage=("Recommended IND", "mean")
)

# Convert into percentage
recommendation["Recommendation_Percentage"] = (
    recommendation["Recommendation_Percentage"] * 100
).round(2)

# Sort by recommendation percentage
recommendation = recommendation.sort_values(
    by="Recommendation_Percentage",
    ascending=False
)

print("\nRecommendation Percentage:")
print(recommendation)

# Save recommendation results
output_folder = project_folder / "outputs"
output_folder.mkdir(parents=True, exist_ok=True)

recommendation.to_csv(
    output_folder / "recommendation_percentage.csv"
)

print("Recommendation analysis saved successfully!")
