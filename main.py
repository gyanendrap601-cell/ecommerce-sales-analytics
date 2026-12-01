import pandas as pd
import numpy as np

df = pd.read_csv(
    "data/raw/Sample - Superstore.csv",
    encoding="latin1"
)

# Display first five rows of the dataset
print(df.head())

# Dataset information
print(df.info())

# Statistical summary
print(df.describe())

# Missing values
print(df.isnull().sum())

# Duplicate records
print("Duplicates:", df.duplicated().sum())

# Number of rows and columns
print("Dataset shape:", df.shape)

# Column names
print(df.columns.tolist())

from src.data_cleaning import clean_data
from src.analysis import analyze_sales
from src.visualization import create_visualizations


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