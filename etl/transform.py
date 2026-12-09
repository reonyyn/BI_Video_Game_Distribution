import pandas as pd
import logging

logging.basicConfig(
    filename="logs/transform.log",
    level=logging.INFO
)

def transform():

    df = pd.read_csv(
        "data/raw/vgsales.csv",
        dtype={
            "Name": "string",
            "Platform": "string",
            "Year": "string",
            "Genre": "string",
            "Publisher": "string"
        }
    )

    text_columns = [
        "Name", "Platform", "Genre", "Publisher"
    ]

    for col in text_columns:
        df[col] = df[col].str.strip()
        df[col] = df[col].replace("", pd.NA)

    year_text = df["Year"].str.strip()

    valid_year = year_text.str.fullmatch(
        r"\d{4}(?:\.0+)?",
        na=False
    )

    df["Year"] = pd.to_numeric(
        year_text.where(valid_year).str.split(".").str[0],
        errors="coerce"
    ).astype("Int64")

    sales_columns = [
        "NA_Sales", "EU_Sales", "JP_Sales",
        "Other_Sales", "Global_Sales"
    ]

    for col in sales_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["validation_status"] = "VALID"

    invalid = (
        df["Name"].isna()
        | df["Platform"].isna()
        | df["Global_Sales"].isna()
        | (df["Global_Sales"] < 0)
    )

    df.loc[invalid, "validation_status"] = "REVIEW"

    def notes(row):
        result = []

        if pd.isna(row["Name"]):
            result.append("Nama game kosong")

        if pd.isna(row["Platform"]):
            result.append("Platform kosong")

        if pd.isna(row["Year"]):
            result.append("Tahun kosong/tidak valid")

        if pd.isna(row["Publisher"]):
            result.append("Publisher kosong")

        if pd.isna(row["Global_Sales"]):
            result.append("Global sales kosong")
        elif row["Global_Sales"] < 0:
            result.append("Global sales negatif")

        return "; ".join(result)

    df["validation_notes"] = df.apply(notes, axis=1)

    df = df.rename(columns={
        "Rank": "source_rank",
        "Name": "game_name",
        "Platform": "platform",
        "Year": "release_year",
        "Genre": "genre",
        "Publisher": "publisher",
        "NA_Sales": "na_sales",
        "EU_Sales": "eu_sales",
        "JP_Sales": "jp_sales",
        "Other_Sales": "other_sales",
        "Global_Sales": "global_sales"
    })

    df.to_csv(
        "data/processed/vgsales_clean.csv",
        index=False
    )

    print("TRANSFORM BERHASIL")
    print("Total data:", len(df))
    print("VALID:", (df["validation_status"] == "VALID").sum())
    print("REVIEW:", (df["validation_status"] == "REVIEW").sum())

    logging.info("Transform berhasil: %s baris", len(df))

    return df


if __name__ == "__main__":
    transform()