import pandas as pd
from pathlib import Path

FILE_PATH = Path("data/raw/vgsales.csv")


def inspect_data():
    print("=" * 60)
    print("INSPEKSI DATA VIDEO GAME SALES")
    print("=" * 60)

    if not FILE_PATH.exists():
        raise FileNotFoundError(
            f"Dataset tidak ditemukan: {FILE_PATH}"
        )

    df = pd.read_csv(FILE_PATH)

    print("\n1. INFORMASI DATASET")
    print("-" * 60)
    print(f"Jumlah baris   : {df.shape[0]}")
    print(f"Jumlah kolom   : {df.shape[1]}")
    print(f"Nama kolom     : {list(df.columns)}")

    print("\n2. TIPE DATA")
    print("-" * 60)
    print(df.dtypes)

    print("\n3. JUMLAH NILAI KOSONG")
    print("-" * 60)
    missing = df.isnull().sum()
    print(missing)

    print("\n4. PERSENTASE NILAI KOSONG")
    print("-" * 60)
    missing_percentage = (
        df.isnull().mean() * 100
    ).round(2)
    print(missing_percentage)

    print("\n5. DATA DUPLIKAT")
    print("-" * 60)
    print(f"Jumlah baris duplikat: {df.duplicated().sum()}")

    print("\n6. STATISTIK DESKRIPTIF")
    print("-" * 60)
    print(df.describe(include="all").to_string())

    print("\n7. JUMLAH NILAI UNIK")
    print("-" * 60)

    for column in df.columns:
        print(
            f"{column}: {df[column].nunique(dropna=True)} nilai unik"
        )

    print("\n8. PEMERIKSAAN KOLOM PENTING")
    print("-" * 60)

    required_columns = [
        "Rank", "Name", "Platform", "Year",
        "Genre", "Publisher", "NA_Sales",
        "EU_Sales", "JP_Sales", "Other_Sales",
        "Global_Sales"
    ]

    for column in required_columns:
        if column in df.columns:
            print(f"[OK] Kolom {column} tersedia")
        else:
            print(f"[PERINGATAN] Kolom {column} tidak ditemukan")

    print("\n9. LIMA DATA TERATAS")
    print("-" * 60)
    print(df.head().to_string(index=False))

    Path("reports").mkdir(parents=True, exist_ok=True)

    report = pd.DataFrame({
        "column": df.columns,
        "data_type": df.dtypes.astype(str).values,
        "missing_values": df.isnull().sum().values,
        "missing_percentage": missing_percentage.values,
        "unique_values": [
            df[column].nunique(dropna=True)
            for column in df.columns
        ]
    })

    report.to_csv(
        "reports/data_inspection.csv",
        index=False
    )

    print("\nLaporan tersimpan di reports/data_inspection.csv")
    print("\nINSPEKSI DATA SELESAI")


if __name__ == "__main__":
    inspect_data()