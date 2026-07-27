from pyspark.sql import SparkSession
from pyspark.sql.functions import udf
from pyspark.sql.types import StringType

spark = SparkSession.builder.appName("UDF Example").getOrCreate()

df = spark.read.csv(
    "Day_14/data/employees.csv",
    header=True,
    inferSchema=True
)

def salary_category(salary):

    if salary >= 80000:
        return "High"

    elif salary >= 60000:
        return "Medium"

    else:
        return "Low"

category_udf = udf(salary_category, StringType())

result = df.withColumn(
    "Salary Category",
    category_udf(df.salary)
)

result.show()

spark.stop()