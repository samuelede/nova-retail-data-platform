import os
import sys

from pyspark.sql import SparkSession

# Make sure Spark workers use the same Python interpreter as the driver
os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable


def create_spark_session():
    """Create (or reuse) a local Spark session for the pipeline."""
    spark = (
        SparkSession.builder
        .appName("NovaRetailOnPrem")
        # Run Spark locally using all available CPU cores
        .master("local[*]")
        # A bit more driver memory for joins on the scaled dataset
        .config("spark.driver.memory", "4g")
        .getOrCreate()
    )

    # Reduce log noise; only show warnings and errors
    spark.sparkContext.setLogLevel("WARN")

    return spark
