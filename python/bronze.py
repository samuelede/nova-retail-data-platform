import os

from python.logger import logger


def bronze_layer(datasets):
    """Bronze layer: persist raw extracted data as-is (no transformations).

    This preserves a historical, untouched copy of every source dataset.
    """
    logger.info("Starting Bronze Layer...")
    os.makedirs("data/bronze", exist_ok=True)

    for name, df in datasets.items():
        # Write each source dataset straight to the bronze folder
        df.toPandas().to_csv(f"data/bronze/{name}.csv", index=False)
        logger.info(f"Bronze written: {name}")

    logger.info("Bronze Layer completed.")
