import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path


def create_visualizations(df, results):
    output_dir = Path("outputs/charts")
    output_dir.mkdir(parents=True, exist_ok=True)

    #  Monthly Revenue
    plt.figure(figsize=(12, 6))
    results["monthly"].plot(kind="line", marker="o")
    plt.title("Monthly Revenue Trend")
    plt.xlabel("Year-Month")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_dir / "01_monthly_revenue.png")
    plt.show()
    plt.close()

    #  Category Sales
    plt.figure(figsize=(9, 5))
    results["category"]["Revenue"].plot(kind="bar", rot=0)
    plt.title("Revenue by Category")
    plt.xlabel("Category")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(output_dir / "02_category_sales.png")
    plt.show()
    plt.close()

    #  Regional Performance
    plt.figure(figsize=(9, 5))
    results["region"]["Revenue"].plot(kind="bar", rot=0)
    plt.title("Regional Revenue Comparison")
    plt.xlabel("Region")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(output_dir / "03_regional_sales.png")
    plt.show()
    plt.close()

    #  Profit Distribution
    plt.figure(figsize=(9, 5))
    df["Profit"].plot(kind="hist", bins=50, range=(-500, 500))
    plt.axvline(0, color="red", linestyle="--", linewidth=1)
    plt.title("Profit Distribution (lines between -$500 and $500)")
    plt.xlabel("Profit")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig(output_dir / "04_profit_distribution.png")
    plt.show()
    plt.close()

    #  Sales vs Profit
    plt.figure(figsize=(9, 5))
    plt.scatter(df["Sales"], df["Profit"], alpha=0.5)
    plt.title("Sales vs Profit")
    plt.xlabel("Sales")
    plt.ylabel("Profit")
    plt.tight_layout()
    plt.savefig(output_dir / "05_sales_vs_profit.png")
    plt.show()
    plt.close()

    # 6. Subcategory Profitability
    plt.figure(figsize=(12, 6))
    results["subcategory"]["Profit"].sort_values().plot(kind="bar")
    plt.title("Profit by Subcategory")
    plt.xlabel("Subcategory")
    plt.ylabel("Profit")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(output_dir / "06_subcategory_profit.png")
    plt.show()
    plt.close()
    
    # 7. Margin by discount level
    bands = pd.cut(df["Discount"], bins=[-0.001, 0, 0.2, 0.4, 1],
                   labels=["0%", "1-20%", "21-40%", "Over 40%"])
    g = df.groupby(bands, observed=True)[["Sales", "Profit"]].sum()
    margin = g["Profit"] / g["Sales"] * 100

    plt.figure(figsize=(9, 5))
    margin.plot(kind="bar", rot=0,
                color=["#2ca02c" if v >= 0 else "#d62728" for v in margin])
    plt.axhline(0, color="black", linewidth=0.8)
    for i, v in enumerate(margin):
        plt.text(i, v + (2 if v >= 0 else -2), f"{v:.1f}%", ha="center",
                 va="bottom" if v >= 0 else "top")
    plt.ylim(margin.min() - 15, margin.max() + 10)
    plt.title("Profit Margin by Discount Level")
    plt.xlabel("Discount")
    plt.ylabel("Profit margin (%)")
    plt.tight_layout()
    plt.savefig(output_dir / "07_margin_by_discount.png")
    plt.show()
    plt.close()

    # 8. Margin by region
    r = df.groupby("Region")[["Sales", "Profit"]].sum()
    region_margin = (r["Profit"] / r["Sales"] * 100).sort_values(ascending=False)

    plt.figure(figsize=(9, 5))
    region_margin.plot(kind="bar", rot=0)
    for i, v in enumerate(region_margin):
        plt.text(i, v + 0.3, f"{v:.1f}%", ha="center")
    plt.title("Profit Margin by Region")
    plt.xlabel("Region")
    plt.ylabel("Profit margin (%)")
    plt.tight_layout()
    plt.savefig(output_dir / "08_margin_by_region.png")
    plt.show()
    plt.close()

    print("All eight charts generated successfully!")

from src.data_cleaning import clean_data
from src.analysis import analyze_sales


def main():
    print("Starting E-Commerce Sales Analytics...")

    # Step 1: Clean dataset
    df = clean_data(
        "data/raw/Sample - Superstore.csv",
        "data/processed/cleaned_superstore.csv"
    )

    # Step 2: Perform analysis
    results = analyze_sales(df)

    # Step 3: Generate charts
    create_visualizations(df, results)

    print("\nProject completed successfully!")


if __name__ == "__main__":
    main()