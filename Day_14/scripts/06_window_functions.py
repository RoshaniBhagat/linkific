from pyspark.sql import SparkSession
from pyspark.sql.window import Window
from pyspark.sql.functions import rank

spark = SparkSession.builder.appName("Window Function").getOrCreate()

df = spark.read.csv(
    "Day_14/data/employees.csv",
    header=True,
    inferSchema=True
)

window = Window.partitionBy("department").orderBy(df.salary.desc())

result = df.withColumn(
    "Rank",
    rank().over(window)
)

result.show()

spark.stop()