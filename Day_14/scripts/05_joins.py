from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Joins").getOrCreate()

employees = spark.read.csv(
    "Day_14/data/employees.csv",
    header=True,
    inferSchema=True
)

sales = spark.read.csv(
    "Day_14/data/sales.csv",
    header=True,
    inferSchema=True
)

joined = employees.join(sales, on="emp_id", how="inner")

print("Employee Sales")

joined.select(
    "name",
    "department",
    "product",
    "amount"
).show()

spark.stop()