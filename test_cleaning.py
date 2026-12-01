from src.data_cleaning import clean_data

df = clean_data(
    "data/raw/Sample - Superstore.csv",
    "data/processed/cleaned_superstore.csv"
)

print(df.head())
print(df.isnull().sum())
print(df.dtypes)