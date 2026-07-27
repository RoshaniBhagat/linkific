from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Day14 Spark Setup") \
    .getOrCreate()

print("=" * 50)
print("Apache Spark Started Successfully")
print("Spark Version:", spark.version)
print("=" * 50)

spark.stop()