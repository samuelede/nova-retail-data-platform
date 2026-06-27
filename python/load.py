import pandas as pd
from sqlalchemy import create_engine, text

from python.config import DB_CONFIG
from python.logger import logger


def get_engine():
    """Create a SQLAlchemy engine from the DB_CONFIG settings."""
    return create_engine(
        f"postgresql://"
        f"{DB_CONFIG['user']}:"
        f"{DB_CONFIG['password']}@"
        f"{DB_CONFIG['host']}:"
        f"{DB_CONFIG['port']}/"
        f"{DB_CONFIG['database']}"
    )


def load_data(csv_file, schema_name, table_name):
    """Load a CSV file into a PostgreSQL table (replacing it if it exists).

    The target schema is created automatically if missing, so the
    pipeline can run end-to-end with no manual SQL setup.
    """
    logger.info(f"Loading {csv_file} into {schema_name}.{table_name}...")

    engine = get_engine()

    # Make sure the schema exists before loading
    with engine.begin() as conn:
        conn.execute(text(f"CREATE SCHEMA IF NOT EXISTS {schema_name}"))

    df = pd.read_csv(csv_file)
    df.to_sql(
        table_name,
        engine,
        schema=schema_name,
        if_exists="replace",
        index=False,
    )

    logger.info(f"Loaded {schema_name}.{table_name} successfully.")
