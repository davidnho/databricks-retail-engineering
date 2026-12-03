"""Reusable transformations for the retail Databricks project."""

from pyspark.sql import DataFrame
from pyspark.sql import functions as F


def clean_transactions(df: DataFrame) -> DataFrame:
    """Deduplicate and validate retail transactions; derive total_amount."""
    return (
        df
        .dropDuplicates(["transaction_id"])
        .filter(F.col("transaction_id").isNotNull())
        .filter(F.col("quantity") > 0)
        .filter(F.col("unit_price") >= 0)
        .filter(F.col("customer_id").isNotNull())
        .withColumn("transaction_date", F.to_date("transaction_date"))
        .withColumn("product", F.initcap(F.trim("product")))
        .withColumn("category", F.initcap(F.trim("category")))
        .withColumn(
            "total_amount",
            F.round(F.col("quantity") * F.col("unit_price"), 2)
        )
    )
