import pandas as pd
import logging
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SOURCE = BASE_DIR / "data" / "raw" / "vgsales.csv"

logging.basicConfig(
    filename="logs/extract.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def extract():
    if not SOURCE.exists():
        raise FileNotFoundError(f"Dataset tidak ditemukan: {SOURCE}")

    df = pd.read_csv(SOURCE)

    required_columns = [
        "Rank", "Name", "Platform", "Year", "Genre",
        "Publisher", "NA_Sales", "EU_Sales",
        "JP_Sales", "Other_Sales", "Global_Sales"
    ]

    missing = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing:
        raise ValueError(f"Kolom tidak ditemukan: {missing}")

    df = df[required_columns]

    print("EXTRACT BERHASIL")
    print("Total data:", len(df))
    print("Total kolom:", len(df.columns))

    logging.info("Extract berhasil: %s baris", len(df))

    return df


if __name__ == "__main__":
    extract()