from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.appName("Data Quality").getOrCreate()

df = spark.read.csv(
    "Day_14/data/employees.csv",
    header=True,
    inferSchema=True
)

print("Missing Values")

df.select([
    col(c).isNull().alias(c)
    for c in df.columns
]).show()

print("Duplicate Employee IDs")

duplicates = df.groupBy("emp_id").count().filter("count > 1")

duplicates.show()

print("Negative Salaries")

df.filter(df.salary < 0).show()

spark.stop()