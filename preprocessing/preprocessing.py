import pandas as pd
from pathlib import Path

INPUT_PATH = Path("data/raw/vgsales.csv")
OUTPUT_PATH = Path("data/processed/vgsales_clean.csv")


def preprocessing():
    print("=" * 60)
    print("PREPROCESSING DATA VIDEO GAME SALES")
    print("=" * 60)

    if not INPUT_PATH.exists():
        raise FileNotFoundError(
            f"Dataset tidak ditemukan: {INPUT_PATH}"
        )

    df = pd.read_csv(INPUT_PATH)

    print(f"\nJumlah data awal: {len(df)}")

    required_columns = [
        "Rank", "Name", "Platform", "Year",
        "Genre", "Publisher", "NA_Sales",
        "EU_Sales", "JP_Sales", "Other_Sales",
        "Global_Sales"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Kolom tidak ditemukan: {missing_columns}"
        )

    df = df[required_columns].copy()

    text_columns = [
        "Name", "Platform", "Genre", "Publisher"
    ]

    for column in text_columns:
        df[column] = df[column].apply(
            lambda value: (
                value.strip()
                if isinstance(value, str)
                else value
            )
        )

        df[column] = df[column].replace("", pd.NA)

    df["Rank"] = pd.to_numeric(
        df["Rank"],
        errors="coerce"
    ).astype("Int64")

    year_text = df["Year"].astype("string").str.strip()

    valid_year = year_text.str.fullmatch(
        r"\d{4}(?:\.0+)?",
        na=False
    )

    df["Year"] = pd.to_numeric(
        year_text.where(valid_year).str.split(".").str[0],
        errors="coerce"
    ).astype("Int64")

    sales_columns = [
        "NA_Sales", "EU_Sales",
        "JP_Sales", "Other_Sales",
        "Global_Sales"
    ]

    for column in sales_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    df["validation_status"] = "Valid"
    df["validation_notes"] = ""

    required_data = ["Name", "Platform"]

    for column in required_data:
        invalid = df[column].isna()

        df.loc[invalid, "validation_status"] = "Invalid"
        df.loc[invalid, "validation_notes"] += (
            f"{column} kosong; "
        )

    invalid_year = (
        df["Year"].notna()
        & ~df["Year"].between(1980, 2020)
    )

    df.loc[invalid_year, "validation_status"] = "Review"
    df.loc[invalid_year, "validation_notes"] += (
        "Tahun di luar rentang dataset; "
    )

    missing_year = df["Year"].isna()

    df.loc[missing_year, "validation_status"] = "Review"
    df.loc[missing_year, "validation_notes"] += (
        "Tahun kosong atau tidak valid; "
    )

    for column in sales_columns:
        invalid_sales = df[column] < 0

        df.loc[invalid_sales, "validation_status"] = "Invalid"
        df.loc[invalid_sales, "validation_notes"] += (
            f"{column} bernilai negatif; "
        )

    duplicate_rows = df.duplicated(
        subset=required_columns,
        keep="first"
    )

    df.loc[duplicate_rows, "validation_status"] = "Invalid"
    df.loc[duplicate_rows, "validation_notes"] += (
        "Baris duplikat; "
    )

    print("\nRINGKASAN PREPROCESSING")
    print("-" * 60)

    print(f"Jumlah data             : {len(df)}")
    print(
        f"Data valid              : "
        f"{(df['validation_status'] == 'Valid').sum()}"
    )
    print(
        f"Data perlu ditinjau     : "
        f"{(df['validation_status'] == 'Review').sum()}"
    )
    print(
        f"Data tidak valid        : "
        f"{(df['validation_status'] == 'Invalid').sum()}"
    )

    print("\nNilai kosong setelah preprocessing:")
    print(df.isnull().sum())

    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_csv(
        OUTPUT_PATH,
        index=False
    )

    print(f"\nData hasil preprocessing tersimpan di: {OUTPUT_PATH}")
    print("PREPROCESSING SELESAI")


if __name__ == "__main__":
    preprocessing()
