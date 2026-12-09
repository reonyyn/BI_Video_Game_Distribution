import os
import pandas as pd
import logging

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)

logging.basicConfig(
    filename="logs/load_raw.log",
    level=logging.INFO
)

def load_raw():

    df = pd.read_csv("data/raw/vgsales.csv")

    with engine.begin() as conn:
        conn.execute(text("""
            CREATE SCHEMA IF NOT EXISTS staging;

            CREATE TABLE IF NOT EXISTS staging.staging_vgsales_raw (
                "Rank" INTEGER,
                "Name" TEXT,
                "Platform" TEXT,
                "Year" TEXT,
                "Genre" TEXT,
                "Publisher" TEXT,
                "NA_Sales" NUMERIC(12,2),
                "EU_Sales" NUMERIC(12,2),
                "JP_Sales" NUMERIC(12,2),
                "Other_Sales" NUMERIC(12,2),
                "Global_Sales" NUMERIC(12,2)
            );
        """))

        conn.execute(text("""
            TRUNCATE TABLE staging.staging_vgsales_raw;
        """))

    df.to_sql(
        "staging_vgsales_raw",
        engine,
        schema="staging",
        if_exists="append",
        index=False,
        chunksize=1000
    )

    print("LOAD RAW BERHASIL")
    print("Jumlah data:", len(df))

    logging.info("Load raw berhasil: %s baris", len(df))


if __name__ == "__main__":
    load_raw()