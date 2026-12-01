import pandas as pd
from pathlib import Path


def clean_data(input_path, output_path):
    # Load dataset
    df = pd.read_csv(input_path, encoding="latin1")

    print("Original shape:", df.shape)

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Convert date columns
    df["Order Date"] = pd.to_datetime(
        df["Order Date"], errors="coerce"
    )

    df["Ship Date"] = pd.to_datetime(
        df["Ship Date"], errors="coerce"
    )

    # Convert numeric columns
    numeric_columns = [
        "Sales", "Profit", "Quantity", "Discount"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column], errors="coerce"
        )

    # Remove rows with missing critical values
    required_columns = [
        "Order Date", "Sales", "Profit",
        "Quantity", "Category", "Region"
    ]

    df = df.dropna(subset=required_columns)

    # Validate invalid numeric values
    df = df[
        (df["Sales"] >= 0) &
        (df["Quantity"] > 0)
    ]

    # Create additional analytical columns
    df["Year"] = df["Order Date"].dt.year
    df["Month"] = df["Order Date"].dt.month
    df["Month_Name"] = df["Order Date"].dt.strftime("%b")
    df["Year_Month"] = df["Order Date"].dt.to_period("M").astype(str)

    # Save cleaned dataset
    Path(output_path).parent.mkdir(
        parents=True, exist_ok=True
    )

    df.to_csv(output_path, index=False)

    print("Cleaned shape:", df.shape)
    print("Cleaning completed!")

    return df
