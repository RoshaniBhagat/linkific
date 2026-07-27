from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, max, min, sum

spark = SparkSession.builder.appName("GroupBy").getOrCreate()

df = spark.read.csv(
    "Day_14/data/employees.csv",
    header=True,
    inferSchema=True
)

df.groupBy("department").agg(
    avg("salary").alias("Average Salary"),
    max("salary").alias("Highest Salary"),
    min("salary").alias("Lowest Salary"),
    sum("salary").alias("Total Salary")
).show()

spark.stop()