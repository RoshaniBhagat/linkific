from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Validation Framework").getOrCreate()

df = spark.read.csv(
    "Day_14/data/employees.csv",
    header=True,
    inferSchema=True
)

print("=" * 50)

assert df.count() > 0, "Dataset is Empty"

assert df.filter(df.salary < 0).count() == 0, "Negative Salary Found"

assert df.filter(df.emp_id.isNull()).count() == 0, "Employee ID Missing"

assert df.groupBy("emp_id").count().filter("count>1").count() == 0, "Duplicate Employee ID"

print("All Validation Checks Passed Successfully")

print("=" * 50)

spark.stop()