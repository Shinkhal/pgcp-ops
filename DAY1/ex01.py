from pyspark.sql import SparkSession

# Create a local Spark session and inspect its version.
spark = SparkSession.builder.master("local[*]").appName("SparkIntro").getOrCreate()
try:
    print("Spark version:", spark.version)
    print("Spark master:", spark.sparkContext.master)
finally:
    spark.stop()
