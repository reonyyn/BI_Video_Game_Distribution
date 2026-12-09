import logging
from pathlib import Path

from extract import extract
from load_raw import load_raw
from transform import transform
from load_clean import load_clean
from load_dimension import load_dimension
from load_fact import load_fact
from validation import validate

Path("logs").mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def run_pipeline():
    try:
        logging.info("===================================")
        logging.info("PIPELINE ETL DIMULAI")
        logging.info("===================================")

        logging.info("Tahap 1: Extract data")
        extract()

        logging.info("Tahap 2: Load data ke Raw Staging")
        load_raw()

        logging.info("Tahap 3: Transform data")
        transform()

        logging.info("Tahap 4: Load data ke Clean Staging")
        load_clean()

        logging.info("Tahap 5: Load tabel dimensi")
        load_dimension()

        logging.info("Tahap 6: Load tabel fakta")
        load_fact()

        logging.info("Tahap 7: Validasi data")
        validate()

        logging.info("PIPELINE ETL SELESAI")
        print("Pipeline ETL selesai dijalankan.")

    except Exception as error:
        logging.exception("PIPELINE ETL GAGAL")
        print(f"Pipeline ETL gagal: {error}")
        raise

if __name__ == "__main__":
    run_pipeline()