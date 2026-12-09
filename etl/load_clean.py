import os
import pandas as pd
import logging

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

engine = create_engine(os.getenv("DATABASE_URL"))

logging.basicConfig(
    filename="logs/load_clean.log",
    level=logging.INFO
)

def load_clean():

    df = pd.read_csv(
        "data/processed/vgsales_clean.csv"
    )

    with engine.begin() as conn:
        conn.execute(text("""
            TRUNCATE TABLE clean.vgsales_clean;
        """))

    df.to_sql(
        "vgsales_clean",
        engine,
        schema="clean",
        if_exists="append",
        index=False,
        chunksize=1000
    )

    print("LOAD CLEAN BERHASIL")
    print("Jumlah data:", len(df))

    logging.info("Load clean berhasil: %s baris", len(df))


if __name__ == "__main__":
    load_clean()