import os

from pyspark.sql.functions import col

from python.logger import logger


def silver_layer(datasets):
    """Silver layer: join sources into one curated, cleaned table."""
    logger.info("Starting Silver Layer processing...")

    orders = datasets["orders"]
    customers = datasets["customers"]
    products = datasets["products"]
    payments = datasets["payments"]
    items = datasets["items"]
    sellers = datasets["sellers"]

    # Build a single wide table by joining all sources.
    # Note: product_id and seller_id come from 'items', so items is
    # joined before products/sellers.
    silver_df = (
        orders
        .join(customers, "customer_id", "left")
        .join(payments, "order_id", "left")
        .join(items, "order_id", "left")
        .join(products, "product_id", "left")
        .join(sellers, "seller_id", "left")
    )

    # Basic data quality: drop rows without a payment value
    silver_df = silver_df.filter(col("payment_value").isNotNull())

    logger.info(f"Silver rows: {silver_df.count()}")

    os.makedirs("data/silver", exist_ok=True)

    # Save a sample for the warehouse load (limit keeps the demo light).
    # Increase or remove .limit() to load the full curated table.
    silver_df.limit(1000).toPandas().to_csv(
        "data/silver/sales_data.csv", index=False
    )

    logger.info("Silver Layer processing completed.")

    return silver_df
