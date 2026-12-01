import pandas as pd
import numpy as np


def analyze_sales(df):
    # Overall business performance
    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_orders = df["Order ID"].nunique()
    total_quantity = df["Quantity"].sum()

    average_order_value = total_sales / total_orders

    profit_margin = (
        total_profit / total_sales
    ) * 100 if total_sales else 0

    print("\n--- BUSINESS OVERVIEW ---")
    print("Revenue:", round(total_sales, 2))
    print("Profit:", round(total_profit, 2))
    print("Orders:", total_orders)
    print("Quantity:", total_quantity)
    print("Average Order Value:", round(average_order_value, 2))
    print("Profit Margin:", round(profit_margin, 2), "%")

    # Monthly sales
    monthly_sales = (
        df.groupby("Year_Month")["Sales"]
        .sum()
        .sort_index()
    )

    # Category performance
    category_sales = (
        df.groupby("Category")
        .agg(
            Revenue=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Quantity=("Quantity", "sum")
        )
        .sort_values("Revenue", ascending=False)
    )

    # Regional performance
    regional_sales = (
        df.groupby("Region")
        .agg(
            Revenue=("Sales", "sum"),
            Profit=("Profit", "sum")
        )
        .sort_values("Revenue", ascending=False)
    )

    # Sub-category performance
    subcategory_sales = (
        df.groupby("Sub-Category")
        .agg(
            Revenue=("Sales", "sum"),
            Profit=("Profit", "sum")
        )
        .sort_values("Profit")
    )

    # Segment performance
    segment_sales = (
        df.groupby("Segment")
        .agg(
            Revenue=("Sales", "sum"),
            Profit=("Profit", "sum")
        )
    )

    # Export analysis results
    monthly_sales.to_csv("outputs/monthly_sales.csv")
    category_sales.to_csv("outputs/category_sales.csv")
    regional_sales.to_csv("outputs/regional_sales.csv")
    subcategory_sales.to_csv("outputs/subcategory_sales.csv")
    segment_sales.to_csv("outputs/segment_sales.csv")

    print("\n--- CATEGORY PERFORMANCE ---")
    print(category_sales)

    print("\n--- REGIONAL PERFORMANCE ---")
    print(regional_sales)

    print("\n--- LOWEST PROFIT SUBCATEGORIES ---")
    print(subcategory_sales.head())

    return {
        "monthly": monthly_sales,
        "category": category_sales,
        "region": regional_sales,
        "subcategory": subcategory_sales,
        "segment": segment_sales
    }