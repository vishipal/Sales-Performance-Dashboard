
import pandas as pd

# Load cleaned dataset
df = pd.read_csv(
    "../dataset/superstore_cleaned.csv",
    parse_dates=["Order Date", "Ship Date"]
)

# 1. Overall Business KPIs
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_quantity = df["Quantity"].sum()
profit_margin = (total_profit / total_sales) * 100

print("===== OVERALL SALES PERFORMANCE =====")
print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Orders:", total_orders)
print("Total Quantity Sold:", total_quantity)
print("Profit Margin:", round(profit_margin, 2), "%")

# 2. Category-wise Analysis
category_analysis = df.groupby("Category").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum")
).round(2)

print("\n===== CATEGORY-WISE ANALYSIS =====")
print(category_analysis)

# 3. Region-wise Analysis
region_analysis = df.groupby("Region").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
).round(2)

print("\n===== REGION-WISE ANALYSIS =====")
print(region_analysis)

# 4. Segment-wise Analysis
segment_analysis = df.groupby("Segment").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
).round(2)

print("\n===== SEGMENT-WISE ANALYSIS =====")
print(segment_analysis)

# 5. Monthly Sales Trend
df["Month"] = df["Order Date"].dt.to_period("M").astype(str)

monthly_sales = df.groupby("Month").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
).round(2)

print("\n===== MONTHLY SALES TREND =====")
print(monthly_sales)

# 6. Save analysis reports
category_analysis.to_csv("../reports/category_analysis.csv")
region_analysis.to_csv("../reports/region_analysis.csv")
segment_analysis.to_csv("../reports/segment_analysis.csv")
monthly_sales.to_csv("../reports/monthly_sales.csv")

print("\nANALYSIS REPORTS SAVED SUCCESSFULLY!")
