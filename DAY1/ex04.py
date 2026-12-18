from pyspark.sql import SparkSession

# Transformations (map, filter, flatMap) build RDD lineage lazily.
# Actions (collect, count, reduce) trigger execution of that lineage.
# collect returns all results to the driver, so use it only for small datasets.

spark = SparkSession.builder.master("local[*]").appName("LazyEvaluation").getOrCreate()
sc = spark.sparkContext
sc.setLogLevel("WARN")

try:
    numbers = sc.parallelize([1, 2, 3, 4, 5], numSlices=2)

    # No action has been called: these transformations build lineage.
    squares = numbers.map(lambda n: n ** 2)
    filtered = squares.filter(lambda n: n > 10)
    print("Transformations defined; no action has been called.")

    # Actions trigger computation.
    print("Filtered squares:", filtered.collect())
    print("Count:", filtered.count())
finally:
    spark.stop()
