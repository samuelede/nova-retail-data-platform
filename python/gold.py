import os

from pyspark.sql.functions import avg, col, count_distinct, round, sum

from python.logger import logger


def gold_layer(silver_df):
    """Gold layer: analytics-ready fact table and business summary."""
    logger.info("Starting Gold Layer processing...")

    # Fact table: the columns analysts care about
    fact_sales = silver_df.select(
        "order_id",
        "customer_id",
        "product_id",
        "seller_id",
        "customer_state",
        "payment_value",
        "product_category_name",
        "freight_value",
    )

    # Business summary: revenue and orders by state + product category
    sales_summary = fact_sales.groupBy(
        "customer_state", "product_category_name"
    ).agg(
        count_distinct("order_id").alias("total_orders"),
        round(sum("payment_value"), 2).alias("total_revenue"),
        round(avg("payment_value"), 2).alias("avg_order_value"),
    )

    os.makedirs("data/gold", exist_ok=True)

    fact_sales.toPandas().to_csv("data/gold/fact_sales.csv", index=False)
    sales_summary.toPandas().to_csv(
        "data/gold/sales_summary.csv", index=False
    )

    logger.info("Gold Layer processing completed.")

    return fact_sales, sales_summary
