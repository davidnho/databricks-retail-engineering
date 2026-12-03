import pytest
from pyspark.sql import SparkSession

from src.transformations import clean_transactions


@pytest.fixture(scope="module")
def spark():
    session = (
        SparkSession.builder
        .master("local[1]")
        .appName("RetailTransformationTests")
        .getOrCreate()
    )
    yield session
    session.stop()


def test_clean_transactions_deduplicates_and_calculates_amount(spark):
    rows = [
        (1, "2026-01-01", 101, " laptop ", " electronics ", 2, 750.0),
        (1, "2026-01-01", 101, " laptop ", " electronics ", 2, 750.0),
        (2, "2026-01-02", 102, "Mouse", "Accessories", 0, 25.0),
    ]
    columns = [
        "transaction_id", "transaction_date", "customer_id",
        "product", "category", "quantity", "unit_price",
    ]
    source = spark.createDataFrame(rows, columns)

    result = clean_transactions(source)

    assert result.count() == 1
    row = result.first()
    assert row["product"] == "Laptop"
    assert row["category"] == "Electronics"
    assert row["total_amount"] == 1500.0


def test_clean_transactions_rejects_negative_price(spark):
    rows = [(3, "2026-01-03", 103, "Pen", "Stationery", 2, -1.0)]
    columns = [
        "transaction_id", "transaction_date", "customer_id",
        "product", "category", "quantity", "unit_price",
    ]
    source = spark.createDataFrame(rows, columns)

    assert clean_transactions(source).count() == 0
