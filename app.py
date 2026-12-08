
from pathlib import Path
import re

import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go


# ---------------------------------------------------------
# 1. PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="Fashion Retail Intelligence",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ---------------------------------------------------------
# 2. PROFESSIONAL DASHBOARD THEME
# ---------------------------------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background-color: #F4F7FA;
    color: #17243A;
}

[data-testid="stSidebar"] {
    background-color: #101D30;
}

[data-testid="stSidebar"] * {
    color: #F2F6FA;
}

[data-testid="stSidebar"] .stRadio label {
    color: #E5EDF5 !important;
    font-weight: 600;
}

.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #14243A;
    margin-bottom: 2px;
}

.subtitle {
    font-size: 14px;
    color: #58677A;
    margin-bottom: 25px;
}

.section-title {
    font-size: 20px;
    font-weight: 750;
    color: #17243A;
    margin-top: 20px;
    margin-bottom: 12px;
}

.kpi-card {
    background: #FFFFFF;
    border: 1px solid #DCE4EC;
    border-radius: 12px;
    padding: 20px;
    min-height: 120px;
    box-shadow: 0 3px 12px rgba(20, 36, 58, 0.05);
}

.kpi-label {
    color: #58677A;
    font-size: 13px;
    font-weight: 600;
    margin-bottom: 9px;
}

.kpi-value {
    color: #14243A;
    font-size: 28px;
    font-weight: 800;
}

.kpi-note {
    color: #087F83;
    font-size: 12px;
    margin-top: 5px;
}

div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #DCE4EC;
    padding: 15px;
    border-radius: 12px;
}

div[data-testid="stMetricLabel"] {
    color: #58677A !important;
}

div[data-testid="stMetricValue"] {
    color: #14243A !important;
    font-weight: 800;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #DCE4EC;
    border-radius: 10px;
}

.stButton button {
    border-radius: 8px;
    font-weight: 600;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------
# 3. LOAD DATASET
# ---------------------------------------------------------

project_folder = Path(__file__).parent
data_path = project_folder / "outputs" / "cleaned_fashion_reviews.csv"

if not data_path.exists():
    st.error("Cleaned dataset not found!")
    st.info(
        "Please run clean_data.py first and check that "
        "outputs/cleaned_fashion_reviews.csv exists."
    )
    st.stop()

df = pd.read_csv(data_path)

required_columns = [
    "Age",
    "Review Text",
    "Rating",
    "Recommended IND",
    "Department Name",
    "Class Name"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    st.error(f"Missing columns in dataset: {missing_columns}")
    st.stop()

df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")
df["Recommended IND"] = pd.to_numeric(
    df["Recommended IND"], errors="coerce"
)

df = df.dropna(subset=["Rating", "Age", "Class Name"])

df["Review Text"] = df["Review Text"].fillna("").astype(str)
df["Class Name"] = df["Class Name"].fillna("Unknown")
df["Department Name"] = df["Department Name"].fillna("Unknown")


# ---------------------------------------------------------
# 4. COLOR PALETTE
# ---------------------------------------------------------

NAVY = "#14243A"
TEAL = "#087F83"
DARK_TEAL = "#034F53"
GOLD = "#C18B4A"
BROWN = "#70451F"
LIGHT_BLUE = "#DCE4EC"
TEXT = "#17243A"

CHART_COLORS = [
    "#087F83",
    "#C18B4A",
    "#405C78",
    "#A65D48",
    "#6D8D91",
    "#70451F",
    "#8A9BAE"
]


# ---------------------------------------------------------
# 5. CHART STYLING FUNCTION
# ---------------------------------------------------------

def style_chart(fig, height=380):

    fig.update_layout(
        template="plotly_white",
        height=height,
        font=dict(
            family="DM Sans",
            size=14,
            color=TEXT
        ),
        title=None,
        margin=dict(
            l=35,
            r=35,
            t=35,
            b=65
        ),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        hoverlabel=dict(
            bgcolor=NAVY,
            font_color="#FFFFFF",
            font_size=14
        ),
        legend=dict(
            font=dict(
                color=TEXT,
                size=12
            ),
            bgcolor="rgba(255,255,255,0)"
        )
    )

    fig.update_xaxes(
        showgrid=True,
        gridcolor="#DCE3EB",
        gridwidth=1,
        zeroline=False,
        showline=True,
        linecolor="#AAB5C3",
        linewidth=1.5,
        tickfont=dict(
            color="#26374D",
            size=12
        ),
        title_font=dict(
            color=NAVY,
            size=14
        ),
        automargin=True
    )

    fig.update_yaxes(
        showgrid=False,
        zeroline=False,
        showline=True,
        linecolor="#AAB5C3",
        linewidth=1.5,
        tickfont=dict(
            color="#26374D",
            size=12
        ),
        title_font=dict(
            color=NAVY,
            size=14
        ),
        automargin=True
    )

    return fig


# ---------------------------------------------------------
# 6. REUSABLE UI FUNCTIONS
# ---------------------------------------------------------

def hero(title, subtitle):
    st.markdown(
        f'<div class="main-title">{title}</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        f'<div class="subtitle">{subtitle}</div>',
        unsafe_allow_html=True
    )


def section(title):
    st.markdown(
        f'<div class="section-title">{title}</div>',
        unsafe_allow_html=True
    )


def kpi(label, value, note=""):
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ---------------------------------------------------------
# 7. SIDEBAR NAVIGATION
# ---------------------------------------------------------

st.sidebar.markdown(
    "<h2 style='color:white;'>✦ FASHION INTELLIGENCE</h2>",
    unsafe_allow_html=True
)

st.sidebar.caption("RETAIL ANALYTICS PLATFORM")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Product Performance",
        "Customer Voice",
        "Review Explorer"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### DATA FILTERS")

departments = sorted(
    df["Department Name"].dropna().unique().tolist()
)

selected_departments = st.sidebar.multiselect(
    "Department",
    departments,
    default=departments
)

categories = sorted(
    df["Class Name"].dropna().unique().tolist()
)

selected_categories = st.sidebar.multiselect(
    "Product Category",
    categories,
    default=categories
)

ratings = sorted(
    df["Rating"].dropna().unique().tolist()
)

selected_ratings = st.sidebar.multiselect(
    "Rating",
    ratings,
    default=ratings
)

min_age = int(df["Age"].min())
max_age = int(df["Age"].max())

age_range = st.sidebar.slider(
    "Customer Age Range",
    min_value=min_age,
    max_value=max_age,
    value=(min_age, max_age)
)


# ---------------------------------------------------------
# 8. APPLY FILTERS
# ---------------------------------------------------------

filtered_df = df[
    df["Department Name"].isin(selected_departments)
    & df["Class Name"].isin(selected_categories)
    & df["Rating"].isin(selected_ratings)
    & df["Age"].between(age_range[0], age_range[1])
].copy()

if filtered_df.empty:
    st.warning(
        "No records match the selected filters. "
        "Please change your filters."
    )
    st.stop()


# ---------------------------------------------------------
# 9. COMMON CALCULATIONS
# ---------------------------------------------------------

total_reviews = len(filtered_df)

average_rating = filtered_df["Rating"].mean()

recommendation_rate = (
    filtered_df["Recommended IND"].mean() * 100
)

total_categories = filtered_df["Class Name"].nunique()

rating_counts = (
    filtered_df["Rating"]
    .value_counts()
    .sort_index()
    .reset_index()
)

rating_counts.columns = ["Rating", "Number of Reviews"]


# ---------------------------------------------------------
# PAGE 1: OVERVIEW
# ---------------------------------------------------------

if page == "Overview":

    hero(
        "Fashion Retail Intelligence",
        "A data-driven view of customer feedback, product performance "
        "and fashion retail trends."
    )

    # KPI ROW

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        kpi(
            "TOTAL REVIEWS",
            f"{total_reviews:,}",
            "Customer feedback records"
        )

    with col2:
        kpi(
            "AVERAGE RATING",
            f"{average_rating:.2f} / 5",
            "Overall product satisfaction"
        )

    with col3:
        kpi(
            "RECOMMENDATION RATE",
            f"{recommendation_rate:.1f}%",
            "Customers recommending products"
        )

    with col4:
        kpi(
            "PRODUCT CATEGORIES",
            f"{total_categories}",
            "Categories represented"
        )

    st.markdown("")
    section("Product & Customer Insights")

    col1, col2 = st.columns(2)

    # MOST REVIEWED CATEGORIES

    with col1:

        category_reviews = (
            filtered_df["Class Name"]
            .value_counts()
            .head(10)
            .sort_values()
            .reset_index()
        )

        category_reviews.columns = [
            "Category",
            "Review Count"
        ]

        fig = px.bar(
            category_reviews,
            x="Review Count",
            y="Category",
            orientation="h",
            color="Review Count",
            color_continuous_scale=[
                "#087F83",
                "#034F53"
            ],
            text="Review Count"
        )

        fig.update_traces(
            textposition="outside",
            textfont=dict(
                color=NAVY,
                size=12
            ),
            cliponaxis=False
        )

        fig.update_layout(
            coloraxis_showscale=False
        )

        fig.update_xaxes(title="Number of Reviews")
        fig.update_yaxes(title="Product Category")

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    # AVERAGE RATINGS

    with col2:

        avg_category = (
            filtered_df.groupby("Class Name")["Rating"]
            .mean()
            .sort_values(ascending=False)
            .head(10)
            .sort_values()
            .reset_index()
        )

        avg_category.columns = [
            "Category",
            "Average Rating"
        ]

        fig = px.bar(
            avg_category,
            x="Average Rating",
            y="Category",
            orientation="h",
            color="Average Rating",
            color_continuous_scale=[
                "#C18B4A",
                "#70451F"
            ],
            text="Average Rating"
        )

        fig.update_traces(
            texttemplate="%{text:.2f}",
            textposition="outside",
            textfont=dict(
                color=NAVY,
                size=12
            ),
            cliponaxis=False
        )

        fig.update_layout(
            coloraxis_showscale=False
        )

        fig.update_xaxes(
            title="Average Rating",
            range=[0, 5.5]
        )

        fig.update_yaxes(title="Product Category")

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    # RATING DISTRIBUTION AND RECOMMENDATIONS

    section("Customer Satisfaction")

    col1, col2 = st.columns(2)

    with col1:

        fig = px.bar(
            rating_counts,
            x="Rating",
            y="Number of Reviews",
            color="Rating",
            color_continuous_scale=[
                "#087F83",
                "#034F53"
            ],
            text="Number of Reviews"
        )

        fig.update_traces(
            textposition="outside",
            textfont=dict(
                color=NAVY,
                size=12
            ),
            cliponaxis=False
        )

        fig.update_layout(
            coloraxis_showscale=False
        )

        fig.update_xaxes(
            title="Customer Rating",
            dtick=1
        )

        fig.update_yaxes(title="Number of Reviews")

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with col2:

        recommendation_counts = (
            filtered_df["Recommended IND"]
            .value_counts()
            .rename(index={
                1: "Recommended",
                0: "Not Recommended"
            })
            .reset_index()
        )

        recommendation_counts.columns = [
            "Recommendation",
            "Count"
        ]

        fig = px.pie(
            recommendation_counts,
            names="Recommendation",
            values="Count",
            hole=0.58,
            color="Recommendation",
            color_discrete_map={
                "Recommended": "#087F83",
                "Not Recommended": "#C18B4A"
            }
        )

        fig.update_traces(
            textinfo="percent+label",
            textfont=dict(
                color="white",
                size=13
            ),
            marker=dict(
                line=dict(
                    color="white",
                    width=3
                )
            )
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    st.caption(
        "All figures update automatically when you change the sidebar filters."
    )


# ---------------------------------------------------------
# PAGE 2: PRODUCT PERFORMANCE
# ---------------------------------------------------------


# ---------------------------------------------------------
# PAGE 2: PRODUCT PERFORMANCE
# ---------------------------------------------------------

elif page == "Product Performance":

    hero(
        "Product Performance",
        "Understand which product categories attract attention "
        "and how customers rate them."
    )

    product_stats = (
        filtered_df.groupby("Class Name")
        .agg(
            Review_Count=("Rating", "count"),
            Average_Rating=("Rating", "mean"),
            Recommendation_Rate=("Recommended IND", "mean")
        )
        .reset_index()
    )

    product_stats["Recommendation_Rate"] *= 100

    # KPI CARDS

    col1, col2 = st.columns(2)

    with col1:
        kpi(
            "CATEGORIES ANALYSED",
            f"{product_stats.shape[0]}",
            "Product categories"
        )

    with col2:
        kpi(
            "AVERAGE CATEGORY RATING",
            f"{product_stats['Average_Rating'].mean():.2f} / 5",
            "Average customer satisfaction"
        )

    # BUBBLE CHART

    section("Review Volume vs Customer Satisfaction")

    fig = px.scatter(
        product_stats,
        x="Review_Count",
        y="Average_Rating",
        size="Recommendation_Rate",
        color="Recommendation_Rate",
        hover_name="Class Name",
        hover_data={
            "Review_Count": True,
            "Average_Rating": ":.2f",
            "Recommendation_Rate": ":.1f"
        },
        color_continuous_scale=[
            "#00666B",
            "#003B40"
        ],
        size_max=45
    )

    fig.update_traces(
        marker=dict(
            line=dict(
                color="#14243A",
                width=1.5
            ),
            opacity=1
        )
    )

    fig.update_xaxes(title="Number of Reviews")
    fig.update_yaxes(
        title="Average Customer Rating",
        range=[0, 5.5]
    )

    st.plotly_chart(
        style_chart(fig, 450),
        use_container_width=True
    )

    st.caption(
        "Each bubble represents a product category. "
        "Larger bubbles indicate a higher recommendation rate."
    )

    # TWO CATEGORY CHARTS

    col1, col2 = st.columns(2)

    with col1:

        section("Highest Rated Categories")

        highest = product_stats.nlargest(
            10, "Average_Rating"
        ).sort_values("Average_Rating")

        fig = px.bar(
            highest,
            x="Average_Rating",
            y="Class Name",
            orientation="h",
            color_discrete_sequence=["#087F83"],
            text="Average_Rating"
        )

        fig.update_traces(
            texttemplate="%{text:.2f}",
            textposition="outside",
            textfont=dict(
                color="#14243A",
                size=14
            ),
            marker_line_color="#034F53",
            marker_line_width=1.2,
            cliponaxis=False
        )

        fig.update_xaxes(
            title="Average Rating",
            range=[0, 5.5],
            title_font=dict(color="#14243A", size=15),
            tickfont=dict(color="#14243A", size=13)
        )

        fig.update_yaxes(
            title="Product Category",
            title_font=dict(color="#14243A", size=15),
            tickfont=dict(color="#14243A", size=13)
        )

        st.plotly_chart(
            style_chart(fig, 450),
            use_container_width=True
        )

    with col2:

        section("Recommendation Rate by Category")

        top_recommendations = product_stats.nlargest(
            10, "Recommendation_Rate"
        ).sort_values("Recommendation_Rate")

        fig = px.bar(
            top_recommendations,
            x="Recommendation_Rate",
            y="Class Name",
            orientation="h",
            color_discrete_sequence=["#C18B4A"],
            text="Recommendation_Rate"
        )

        fig.update_traces(
            texttemplate="%{text:.1f}%",
            textposition="outside",
            textfont=dict(
                color="#14243A",
                size=14
            ),
            marker_line_color="#70451F",
            marker_line_width=1.2,
            cliponaxis=False
        )

        fig.update_xaxes(
            title="Recommendation Rate (%)",
            range=[0, 110],
            title_font=dict(color="#14243A", size=15),
            tickfont=dict(color="#14243A", size=13)
        )

        fig.update_yaxes(
            title="Product Category",
            title_font=dict(color="#14243A", size=15),
            tickfont=dict(color="#14243A", size=13)
        )

        st.plotly_chart(
            style_chart(fig, 450),
            use_container_width=True
        )

    # DATA TABLE

    section("Detailed Product Performance")

    display_stats = product_stats.copy()

    display_stats["Average_Rating"] = (
        display_stats["Average_Rating"].round(2)
    )

    display_stats["Recommendation_Rate"] = (
        display_stats["Recommendation_Rate"].round(2)
    )

    display_stats = display_stats.rename(columns={
        "Class Name": "Product Category",
        "Review_Count": "Total Reviews",
        "Average_Rating": "Average Rating",
        "Recommendation_Rate": "Recommendation Rate (%)"
    })

    st.dataframe(
        display_stats.sort_values(
            "Total Reviews",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True,
        height=450
    )

# ---------------------------------------------------------
# PAGE 3: CUSTOMER VOICE
# ---------------------------------------------------------

elif page == "Customer Voice":

    hero(
        "Customer Voice Analytics",
        "Explore customer review language and identify commonly "
        "mentioned product attributes."
    )

    # KEYWORD ANALYSIS

    keywords = {
        "Fit": r"\bfit|fitting|fitted\b",
        "Size": r"\bsize|sizing\b",
        "Quality": r"\bquality|poor quality\b",
        "Fabric": r"\bfabric|material\b",
        "Length": r"\blength|long|short\b",
        "Color": r"\bcolor|colour\b",
        "Comfort": r"\bcomfort|comfortable\b"
    }

    review_text = filtered_df["Review Text"].str.lower()

    issue_data = []

    for keyword, pattern in keywords.items():

        count = review_text.str.contains(
            pattern,
            regex=True,
            na=False
        ).sum()

        issue_data.append({
            "Keyword": keyword,
            "Mentions": count
        })

    issue_df = pd.DataFrame(issue_data)

    section("What Are Customers Talking About?")

    fig = px.bar(
        issue_df.sort_values("Mentions"),
        x="Mentions",
        y="Keyword",
        orientation="h",
        color="Mentions",
        color_continuous_scale=[
            "#C18B4A",
            "#70451F"
        ],
        text="Mentions"
    )

    fig.update_traces(
        textposition="outside",
        textfont=dict(color=NAVY, size=13),
        cliponaxis=False
    )

    fig.update_layout(coloraxis_showscale=False)

    fig.update_xaxes(title="Number of Review Mentions")
    fig.update_yaxes(title="Product Attribute")

    st.plotly_chart(
        style_chart(fig, 420),
        use_container_width=True
    )

    st.caption(
        "These are keyword mentions, not confirmed negative complaints. "
        "A review can mention more than one attribute."
    )

    # AGE ANALYSIS

    section("Customer Demographics")

    col1, col2 = st.columns(2)

    with col1:

        fig = px.histogram(
            filtered_df,
            x="Age",
            nbins=25,
            color_discrete_sequence=["#087F83"],
            opacity=0.9
        )

        fig.update_traces(
            marker_line_color="white",
            marker_line_width=1
        )

        fig.update_xaxes(title="Customer Age")
        fig.update_yaxes(title="Number of Reviews")

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with col2:

        fig = px.box(
            filtered_df,
            x="Rating",
            y="Age",
            color="Rating",
            color_discrete_sequence=CHART_COLORS,
            points="outliers"
        )

        fig.update_xaxes(
            title="Customer Rating",
            dtick=1
        )

        fig.update_yaxes(title="Customer Age")

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    # CUSTOMER REVIEW EXAMPLES

    section("Customer Review Samples")

    review_samples = filtered_df[
        filtered_df["Review Text"].str.strip() != ""
    ].sample(
        min(5, len(filtered_df)),
        random_state=42
    )

    for _, row in review_samples.iterrows():

        with st.expander(
            f"Rating: {row['Rating']} / 5 | "
            f"Category: {row['Class Name']}"
        ):

            st.write(row["Review Text"])

            st.caption(
                f"Age: {int(row['Age'])} | "
                f"Department: {row['Department Name']}"
            )


# ---------------------------------------------------------
# PAGE 4: REVIEW EXPLORER
# ---------------------------------------------------------

elif page == "Review Explorer":

    hero(
        "Review Explorer",
        "Search, filter and investigate individual customer reviews."
    )

    search_text = st.text_input(
        "Search customer reviews",
        placeholder="Example: comfortable, fabric, fitting, size..."
    )

    col1, col2 = st.columns(2)

    with col1:

        review_rating = st.multiselect(
            "Filter by rating",
            sorted(filtered_df["Rating"].unique()),
            default=sorted(filtered_df["Rating"].unique())
        )

    with col2:

        recommendation_filter = st.selectbox(
            "Recommendation status",
            [
                "All",
                "Recommended",
                "Not Recommended"
            ]
        )

    explorer_df = filtered_df.copy()

    explorer_df = explorer_df[
        explorer_df["Rating"].isin(review_rating)
    ]

    if recommendation_filter == "Recommended":

        explorer_df = explorer_df[
            explorer_df["Recommended IND"] == 1
        ]

    elif recommendation_filter == "Not Recommended":

        explorer_df = explorer_df[
            explorer_df["Recommended IND"] == 0
        ]

    if search_text.strip():

        explorer_df = explorer_df[
            explorer_df["Review Text"].str.contains(
                re.escape(search_text),
                case=False,
                na=False
            )
        ]

    section("Search Results")

    st.metric(
        "Matching Reviews",
        f"{len(explorer_df):,}"
    )

    if explorer_df.empty:

        st.warning("No reviews found. Try a different search.")

    else:

        display_columns = [
            "Age",
            "Rating",
            "Recommended IND",
            "Department Name",
            "Class Name",
            "Review Text"
        ]

        st.dataframe(
            explorer_df[display_columns],
            use_container_width=True,
            hide_index=True,
            height=450
        )

        csv_data = explorer_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="Download Filtered Reviews (CSV)",
            data=csv_data,
            file_name="fashion_filtered_reviews.csv",
            mime="text/csv"
        )

    st.markdown("---")

    section("Review Explorer Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Matching Reviews",
            f"{len(explorer_df):,}"
        )

    with col2:

        if not explorer_df.empty:
            st.metric(
                "Average Rating",
                f"{explorer_df['Rating'].mean():.2f} / 5"
            )
        else:
            st.metric("Average Rating", "N/A")

    with col3:

        if not explorer_df.empty:

            matching_recommendation = (
                explorer_df["Recommended IND"].mean() * 100
            )

            st.metric(
                "Recommendation Rate",
                f"{matching_recommendation:.1f}%"
            )

        else:
            st.metric("Recommendation Rate", "N/A")


# ---------------------------------------------------------
# 10. FOOTER
# ---------------------------------------------------------

st.markdown("---")

st.markdown(
    """
    <div style="
        text-align:center;
        color:#58677A;
        font-size:12px;
        padding:10px;
    ">
        FASHION RETAIL INTELLIGENCE PLATFORM
        <br>
        Customer Analytics | Product Insights | Review Intelligence
    </div>
    """,
    unsafe_allow_html=True
)
