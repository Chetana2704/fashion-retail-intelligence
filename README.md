# Fashion Retail Intelligence – Customer Review Analytics

## Project Overview

Fashion Retail Intelligence is a data analytics project that analyses customer reviews from an e-commerce clothing dataset.

The project focuses on understanding customer satisfaction, product category performance, recommendation patterns and frequently discussed product attributes.

An interactive dashboard built using Streamlit and Plotly helps users explore the results through charts, filters and customer review analysis.

## Problem Statement

Fashion retailers receive large amounts of customer feedback. Understanding this feedback can help businesses identify customer preferences, evaluate product performance and discover areas that may need improvement.

This project uses data analytics and visualization to convert customer reviews into meaningful business insights.

## Project Objectives

- Analyse customer ratings and reviews.
- Identify the most reviewed product categories.
- Compare average ratings across product categories.
- Analyse customer product recommendation patterns.
- Identify frequently mentioned topics such as fit, size, fabric and comfort.
- Build an interactive dashboard for exploring customer feedback.

## Dataset

**Dataset:** Women's E-Commerce Clothing Reviews

The dataset contains customer review information, including:

- Customer age
- Product rating
- Review title and text
- Product category
- Department
- Recommendation indicator
- Positive feedback count

Dataset source: Kaggle

## Technologies Used

- Python
- Pandas
- Streamlit
- Plotly
- VS Code

## Project Workflow

1. Data collection
2. Data cleaning and preprocessing
3. Exploratory data analysis
4. Customer review keyword analysis
5. Business insight generation
6. Interactive dashboard development

## Dashboard Features

### 1. Overview
Displays important performance indicators, review distribution, average ratings and recommendation patterns.

### 2. Product Performance
Compares product categories using review volume, average customer ratings and recommendation rates.

### 3. Customer Voice
Explores commonly mentioned product attributes and customer demographics.

### 4. Review Explorer
Allows users to search, filter and inspect individual customer reviews.


## Business Insights

### 1. Product Category Demand

Dresses received the highest number of customer reviews, with 6,145 reviews, followed by Knits with 4,626 reviews and Blouses with 2,983 reviews. This indicates that these categories attract the greatest customer engagement in the dataset. Retailers can use this information to understand which product categories receive more customer attention.

### 2. Customer Satisfaction

Among the categories analysed, Trend received the lowest average rating of 3.84 out of 5, based on 118 reviews. Dresses, Blouses and Knits also received relatively lower average ratings compared with the highest-rated categories. This suggests that retailers should investigate customer feedback for these categories to identify possible product improvement opportunities.

### 3. Fit and Sizing

Fit was mentioned in 9,113 reviews, representing approximately 40.25% of all reviews. Size was mentioned in 7,547 reviews, representing 33.33% of reviews. These findings show that fit and sizing are frequently discussed by customers. Retailers could review size charts, fitting consistency and product descriptions to help customers make better purchasing decisions.

### 4. Fabric and Product Quality

Fabric was mentioned in 6,562 reviews, representing 28.98% of reviews, while quality was mentioned in 2,198 reviews, representing 9.71%. This indicates that customers frequently discuss material and product quality. Retailers could examine these reviews to understand whether product materials and quality meet customer expectations.

### 5. Product Recommendations

Trend had the lowest recommendation rate at approximately 74.58%, followed by Swim at 79.52% and Sweaters at 79.71%. In comparison, categories such as Dresses and Blouses had recommendation rates of approximately 80.52% and 80.66%, respectively. Retailers could investigate the reviews of lower-recommendation categories to identify potential areas for improvement.

*Note: Review-topic counts represent keyword mentions and may include both positive and negative comments. They should not be interpreted as confirmed complaints.*

## How to Run the Project

### Step 1: Clone or download the repository

### Step 2: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Add the cleaned dataset

Place the cleaned CSV in the `outputs` folder using the filename expected by the application:

`cleaned_fashion_reviews.csv`

### Step 4: Run the dashboard

```bash
python -m streamlit run app.py
```

## Project Structure

```text
fashion-tech-project/
│
├── app.py
├── clean_data.py
├── analyzed_data.py
├── business_insights.py
├── visualized_data.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
├── outputs/
└── screenshots/
```

## Future Improvements

- Sentiment analysis of customer reviews.
- More detailed negative and positive feedback classification.
- Product recommendation analysis.
- Deployment of the dashboard online.
- Additional business performance indicators.

## Author

**Chetana Pagare**

AI & Data Science Engineering Student

**Project Area:** Fashion Technology | Data Analytics | Retail Intelligence
