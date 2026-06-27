from python.bronze import bronze_layer
from python.extract import extract
from python.gold import gold_layer
from python.load import load_data
from python.logger import logger
from python.scale_data import scale_data
from python.silver import silver_layer
from python.spark_session import create_spark_session


def run_pipeline():
    """Run the full Bronze -> Silver -> Gold -> Load pipeline."""
    logger.info("Starting ETL pipeline...")

    spark = create_spark_session()

    try:
        # 1. Extract raw CSVs into Spark DataFrames
        datasets = extract(spark)

        # 2. Bronze: persist raw data untouched
        bronze_layer(datasets)

        # 3. (Optional) scale key datasets to simulate larger volumes.
        #    multiplier=1 keeps original size; raise it to stress test.
        datasets["orders"] = scale_data(datasets["orders"], 1)
        datasets["items"] = scale_data(datasets["items"], 1)
        datasets["payments"] = scale_data(datasets["payments"], 1)

        # 4. Silver: clean + join into a curated table
        silver_df = silver_layer(datasets)

        # 5. Gold: build analytics-ready outputs
        gold_layer(silver_df)

        # 6. Load curated + gold outputs into PostgreSQL
        load_data("data/silver/sales_data.csv", "silver", "sales_data")
        load_data("data/gold/fact_sales.csv", "gold", "fact_sales")
        load_data("data/gold/sales_summary.csv", "gold", "sales_summary")

        logger.info("ETL pipeline completed successfully.")

    finally:
        # Always release Spark resources
        spark.stop()


if __name__ == "__main__":
    run_pipeline() 
