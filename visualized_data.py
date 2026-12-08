
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# =====================================
# STEP 1: PROJECT FOLDER
# =====================================

project_folder = Path(__file__).parent
output_folder = project_folder / "outputs"

chart_folder = output_folder / "charts"
chart_folder.mkdir(parents=True, exist_ok=True)

# =====================================
# STEP 2: LOAD ANALYSIS FILES
# =====================================

category_reviews = pd.read_csv(
    output_folder / "most_reviewed_categories.csv",
    index_col=0
).iloc[:, 0]

category_rating = pd.read_csv(
    output_folder / "average_rating_by_category.csv",
    index_col=0
)

recommendation = pd.read_csv(
    output_folder / "recommendation_percentage.csv",
    index_col=0
)

issue_analysis = pd.read_csv(
    output_folder / "common_review_issues.csv"
)

print("Analysis files loaded successfully!")

# =====================================
# STEP 3: CREATE ONE DASHBOARD
# =====================================

fig, axes = plt.subplots(2, 2, figsize=(16, 11))

fig.suptitle(
    "Fashion Review Analytics Dashboard",
    fontsize=18
)

# =====================================
# CHART 1: MOST REVIEWED CATEGORIES
# =====================================

category_reviews.head(10).sort_values(
    ascending=True
).plot(
    kind="barh",
    ax=axes[0, 0]
)

axes[0, 0].set_title("Most Reviewed Clothing Categories")
axes[0, 0].set_xlabel("Number of Reviews")
axes[0, 0].set_ylabel("Clothing Category")

# =====================================
# CHART 2: AVERAGE RATINGS
# =====================================

category_rating["Average_Rating"].sort_values(
    ascending=True
).tail(10).plot(
    kind="barh",
    ax=axes[0, 1]
)

axes[0, 1].set_title("Top 10 Categories by Average Rating")
axes[0, 1].set_xlabel("Average Rating (out of 5)")
axes[0, 1].set_ylabel("Clothing Category")

# =====================================
# CHART 3: RECOMMENDATION PERCENTAGE
# =====================================

recommendation["Recommendation_Percentage"].sort_values(
    ascending=True
).tail(10).plot(
    kind="barh",
    ax=axes[1, 0]
)

axes[1, 0].set_title("Top 10 Categories by Recommendation")
axes[1, 0].set_xlabel("Recommendation Percentage (%)")
axes[1, 0].set_ylabel("Clothing Category")

# =====================================
# CHART 4: COMMON REVIEW ISSUES
# =====================================

issue_analysis.sort_values(
    by="Reviews_Mentioning_Issue",
    ascending=True
).plot(
    x="Issue",
    y="Reviews_Mentioning_Issue",
    kind="barh",
    legend=False,
    ax=axes[1, 1]
)

axes[1, 1].set_title("Common Customer Review Issues")
axes[1, 1].set_xlabel("Number of Reviews")
axes[1, 1].set_ylabel("Review Issue")

# =====================================
# STEP 4: SAVE DASHBOARD
# =====================================

plt.tight_layout(rect=[0, 0, 1, 0.96])

plt.savefig(
    chart_folder / "fashion_analytics_dashboard.png",
    dpi=300
)

# Display all four charts together
plt.show()

print("\nAll four charts created successfully!")
print("Dashboard saved at:", chart_folder)
