from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("DataFrame Operations").getOrCreate()

df = spark.read.csv(
    "Day_14/data/employees.csv",
    header=True,
    inferSchema=True
)

print("Select Columns")
df.select("name", "salary").show()

print("Employees Salary > 60000")
df.filter(df.salary > 60000).show()

print("Sort by Salary")
df.orderBy(df.salary.desc()).show()

print("Department = IT")
df.filter(df.department == "IT").show()

spark.stop()