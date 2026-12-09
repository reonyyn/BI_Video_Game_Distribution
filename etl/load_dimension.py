import os
import logging

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

engine = create_engine(os.getenv("DATABASE_URL"))

logging.basicConfig(
    filename="logs/load_dimension.log",
    level=logging.INFO
)

def load_dimension():

    queries = [

        # Dim Game
        """
        INSERT INTO dwh.dim_game (game_name)
        SELECT DISTINCT game_name
        FROM clean.vgsales_clean
        WHERE game_name IS NOT NULL
        ON CONFLICT (game_name) DO NOTHING;
        """,

        # Dim Platform
        """
        INSERT INTO dwh.dim_platform (platform_name)
        SELECT DISTINCT platform
        FROM clean.vgsales_clean
        WHERE platform IS NOT NULL
        ON CONFLICT (platform_name) DO NOTHING;
        """,

        # Dim Genre
        """
        INSERT INTO dwh.dim_genre (genre_name)
        SELECT DISTINCT genre
        FROM clean.vgsales_clean
        WHERE genre IS NOT NULL
        ON CONFLICT (genre_name) DO NOTHING;
        """,

        # Dim Publisher
        """
        INSERT INTO dwh.dim_publisher (publisher_name)
        SELECT DISTINCT publisher
        FROM clean.vgsales_clean
        WHERE publisher IS NOT NULL
        ON CONFLICT (publisher_name) DO NOTHING;
        """,

        # Publisher kosong
        """
        INSERT INTO dwh.dim_publisher (publisher_name)
        VALUES ('Unknown Publisher')
        ON CONFLICT (publisher_name) DO NOTHING;
        """,

        # Dim Release Year
        """
        INSERT INTO dwh.dim_release_year (
            release_year, decade
        )
        SELECT DISTINCT
            release_year,
            (release_year / 10) * 10
        FROM clean.vgsales_clean
        WHERE release_year IS NOT NULL
        ON CONFLICT (release_year) DO NOTHING;
        """,

        # Dim Region
        """
        INSERT INTO dwh.dim_region (
            region_name, region_code
        )
        VALUES
            ('North America', 'NA'),
            ('Europe', 'EU'),
            ('Japan', 'JP'),
            ('Other', 'OTHER')
        ON CONFLICT (region_code) DO NOTHING;
        """
    ]

    with engine.begin() as conn:
        for query in queries:
            conn.execute(text(query))

    print("LOAD DIMENSION BERHASIL")

    logging.info("Load dimension berhasil")


if __name__ == "__main__":
    load_dimension()