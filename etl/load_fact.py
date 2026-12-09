import os
import logging

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

engine = create_engine(os.getenv("DATABASE_URL"))

logging.basicConfig(
    filename="logs/load_fact.log",
    level=logging.INFO
)

def load_fact():

    queries = [

        """
        TRUNCATE TABLE
            dwh.fact_game_sales_summary,
            dwh.fact_platform_sales,
            dwh.fact_genre_sales,
            dwh.fact_regional_sales,
            dwh.fact_yearly_sales
        RESTART IDENTITY;
        """,

        """
        INSERT INTO dwh.fact_game_sales_summary (
            game_key,
            platform_key,
            publisher_key,
            na_sales,
            eu_sales,
            jp_sales,
            other_sales,
            global_sales
        )
        SELECT
            g.game_key,
            p.platform_key,
            pu.publisher_key,
            c.na_sales,
            c.eu_sales,
            c.jp_sales,
            c.other_sales,
            c.global_sales
        FROM clean.vgsales_clean c
        JOIN dwh.dim_game g
            ON g.game_name = c.game_name
        JOIN dwh.dim_platform p
            ON p.platform_name = c.platform
        JOIN dwh.dim_publisher pu
            ON pu.publisher_name =
                COALESCE(c.publisher, 'Unknown Publisher')
        WHERE c.game_name IS NOT NULL
          AND c.platform IS NOT NULL;
        """,

        """
        INSERT INTO dwh.fact_platform_sales (
            platform_key,
            total_global_sales,
            total_game_records
        )
        SELECT
            p.platform_key,
            SUM(c.global_sales),
            COUNT(*)
        FROM clean.vgsales_clean c
        JOIN dwh.dim_platform p
            ON p.platform_name = c.platform
        GROUP BY p.platform_key;
        """,

        """
        INSERT INTO dwh.fact_genre_sales (
            genre_key,
            total_global_sales,
            total_game_records
        )
        SELECT
            g.genre_key,
            SUM(c.global_sales),
            COUNT(*)
        FROM clean.vgsales_clean c
        JOIN dwh.dim_genre g
            ON g.genre_name = c.genre
        GROUP BY g.genre_key;
        """,

        """
        INSERT INTO dwh.fact_regional_sales (
            region_key,
            platform_key,
            total_regional_sales,
            total_game_records
        )
        SELECT
            r.region_key,
            p.platform_key,
            SUM(v.sales_value),
            COUNT(*)
        FROM clean.vgsales_clean c
        JOIN dwh.dim_platform p
            ON p.platform_name = c.platform
        CROSS JOIN LATERAL (
            VALUES
                ('NA', c.na_sales),
                ('EU', c.eu_sales),
                ('JP', c.jp_sales),
                ('OTHER', c.other_sales)
        ) AS v(region_code, sales_value)
        JOIN dwh.dim_region r
            ON r.region_code = v.region_code
        WHERE v.sales_value IS NOT NULL
        GROUP BY r.region_key, p.platform_key;
        """,

        """
        INSERT INTO dwh.fact_yearly_sales (
            year_key,
            total_global_sales,
            total_game_records
        )
        SELECT
            y.year_key,
            SUM(c.global_sales),
            COUNT(*)
        FROM clean.vgsales_clean c
        JOIN dwh.dim_release_year y
            ON y.release_year = c.release_year
        WHERE c.release_year IS NOT NULL
        GROUP BY y.year_key;
        """
    ]

    with engine.begin() as conn:
        for query in queries:
            conn.execute(text(query))

    print("LOAD FACT BERHASIL")

    logging.info("Load fact berhasil")


if __name__ == "__main__":
    load_fact()