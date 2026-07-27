from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Read CSV").getOrCreate()

employees = spark.read.csv(
   "Day_14/data/employees.csv",
    header=True,
    inferSchema=True
)

print("Schema")
employees.printSchema()

print("First Five Rows")
employees.show(5)

print("Total Records:", employees.count())

spark.stop()