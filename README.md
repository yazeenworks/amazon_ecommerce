#Amazon‑Style E‑commerce Revenue Dashboard 

This project analyzes an e‑commerce sales dataset to identify key revenue drivers by product category, city, device, and payment method, and visualizes the results in an interactive Power BI dashboard. The goal is to help business stakeholders focus on high‑value segments and make data‑driven inventory and marketing decisions.

Objectives
Clean raw e‑commerce transaction data and prepare it for analysis (Python + SQL).
Build a reproducible pipeline from CSV files into a SQLite database.
Answer business questions about revenue by category, city, device, and payment method.
Design an interactive Power BI dashboard for non‑technical stakeholders.

Dataset
Source: E‑commerce sales data (transactions with columns like date, city, category, device, payment method, and revenue).
Size: ~1M rows of order‑level data.
Structure: Imported into SQLite and linked to Power BI using cleaned tables.
Tech Stack :

Python (pandas) for data cleaning and preprocessing.
SQLite / SQL for structured analysis queries.
Power BI for interactive dashboard and visual storytelling.
Excel / Google Sheets for quick checks and minor formatting.

Key Business Questions :
Which product categories generate the most revenue?
Which cities contribute the highest revenue?
How do revenue patterns differ by payment method (COD vs others)?
How does device type (mobile vs desktop) impact revenue?
How does revenue trend over time?

Features :
KPI cards for total revenue and key segment revenues (e.g., top category and top city).
Revenue breakdown by product category and by city (bar charts).
Monthly revenue trend with filters/slicers for city and category.
Segmentation by payment method and device type to identify high‑value combinations.
Clean, minimal layout so business users can quickly read insights.

Files in This Repository :
  clean_data.py – Python script for cleaning the raw CSV and exporting clean tables.

  ecommerce.sqlite – SQLite database containing the cleaned tables (optional if large).

  analysis_queries.sql – SQL queries used to answer the business questions.

  amazon_ecommerce.pbix – Power BI dashboard file.

How to Use : 
Clone this repository.
Open analysis_queries.sql in any SQL editor connected to ecommerce.sqlite to run the analysis queries.
Open amazon_ecommerce.pbix in Power BI Desktop.
Refresh data connections if needed and interact with the dashboard filters and visuals.

Insights (Examples):
  ## Dashboard Preview

![E-commerce Revenue Dashboard](./images/dashboard-overview.png)
Electronics emerges as the top‑revenue category, suggesting a strong focus area for promotions and inventory.

Delhi shows the highest revenue among cities, supporting region‑specific marketing strategies.

COD orders made on mobile devices contribute a large share of revenue, highlighting the importance of mobile UX and cash‑on‑delivery options.

Future Improvements
Add customer‑level metrics (CLV, repeat purchase behavior) if more data is available.

Extend the model to include profitability and discount analysis.

Deploy the dashboard online (Power BI Publish to web or portfolio site embed).
