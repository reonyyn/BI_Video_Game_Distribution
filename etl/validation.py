import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

engine = create_engine(os.getenv("DATABASE_URL"))

def validate():

    queries = {
        "Raw Staging":
            "SELECT COUNT(*) FROM staging.staging_vgsales_raw",

        "Clean Staging":
            "SELECT COUNT(*) FROM clean.vgsales_clean",

        "Dim Game":
            "SELECT COUNT(*) FROM dwh.dim_game",

        "Dim Platform":
            "SELECT COUNT(*) FROM dwh.dim_platform",

        "Dim Genre":
            "SELECT COUNT(*) FROM dwh.dim_genre",

        "Dim Publisher":
            "SELECT COUNT(*) FROM dwh.dim_publisher",

        "Dim Release Year":
            "SELECT COUNT(*) FROM dwh.dim_release_year",

        "Dim Region":
            "SELECT COUNT(*) FROM dwh.dim_region",

        "Fact Game Sales Summary":
            "SELECT COUNT(*) FROM dwh.fact_game_sales_summary",

        "Fact Platform Sales":
            "SELECT COUNT(*) FROM dwh.fact_platform_sales",

        "Fact Genre Sales":
            "SELECT COUNT(*) FROM dwh.fact_genre_sales",

        "Fact Regional Sales":
            "SELECT COUNT(*) FROM dwh.fact_regional_sales",

        "Fact Yearly Sales":
            "SELECT COUNT(*) FROM dwh.fact_yearly_sales"
    }

    print("\n========== HASIL VALIDASI ETL ==========")

    with engine.connect() as conn:

        for name, query in queries.items():

            result = conn.execute(
                text(query)
            ).scalar_one()

            print(f"{name:<30}: {result}")

        totals = conn.execute(text("""
            SELECT
                (SELECT COALESCE(SUM(global_sales), 0)
                 FROM clean.vgsales_clean) AS clean_total,

                (SELECT COALESCE(SUM(total_global_sales), 0)
                 FROM dwh.fact_platform_sales) AS platform_total,

                (SELECT COALESCE(SUM(total_global_sales), 0)
                 FROM dwh.fact_genre_sales) AS genre_total,

                (SELECT COALESCE(SUM(total_regional_sales), 0)
                 FROM dwh.fact_regional_sales) AS regional_total,

                (SELECT COALESCE(SUM(total_global_sales), 0)
                 FROM dwh.fact_yearly_sales) AS yearly_total
        """)).mappings().one()

    print("\n========== REKONSILIASI SALES ==========")

    for name, value in totals.items():
        print(f"{name:<20}: {float(value):,.2f}")

    print("\nVALIDASI SELESAI")


if __name__ == "__main__":
    validate()