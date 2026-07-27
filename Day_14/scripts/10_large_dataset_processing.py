from pyspark.sql import SparkSession
from pyspark.sql.functions import sum

spark = SparkSession.builder \
    .appName("Large Dataset Processing") \
    .getOrCreate()

df = spark.read.csv(
    "Day_14/data/sales.csv",
    header=True,
    inferSchema=True
)

print("Total Records")

print(df.count())

print("Partition Count")

print(df.rdd.getNumPartitions())

print("Sales by Product")

df.groupBy("product") \
    .agg(sum("amount").alias("Total Sales")) \
    .show()

print("Top 10 Sales")

df.orderBy(df.amount.desc()).show(10)

spark.stop()