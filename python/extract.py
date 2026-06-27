from python.logger import logger


def extract(spark):
    """Read all raw Olist CSV files into Spark DataFrames.

    Returns a dict: {dataset_name: spark_dataframe}
    """
    logger.info("Extracting data...")

    dataset = {}

    # Map a short name -> raw CSV file in data/raw
    files = {
        "orders": "olist_orders_dataset.csv",
        "items": "olist_order_items_dataset.csv",
        "products": "olist_products_dataset.csv",
        "customers": "olist_customers_dataset.csv",
        "sellers": "olist_sellers_dataset.csv",
        "payments": "olist_order_payments_dataset.csv",
        "reviews": "olist_order_reviews_dataset.csv",
    }

    for name, file in files.items():
        dataset[name] = spark.read.csv(
            f"data/raw/{file}",
            header=True,
            inferSchema=True,
        )
        logger.info(f"{name}: {dataset[name].count()} rows")

    return dataset
