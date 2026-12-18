from pathlib import Path

from pyspark.sql import SparkSession

spark = SparkSession.builder.master("local[*]").appName("MapVsFlatMap").getOrCreate()
sc = spark.sparkContext
sc.setLogLevel("WARN")

try:
    # Assign the RDD to a variable
    with Path(__file__).with_name('data.txt').open(encoding='utf-8') as f:
        lines = sc.parallelize(f.readlines(), numSlices=2)

    # MAP (1-to-1: list of lists)
    mapped = lines.map(lambda line: line.strip().split())
    print(f'Mapped Output: {mapped.collect()}')

    # FLATMAP (1-to-N: flattened list of words)
    words = lines.flatMap(lambda line: line.lower().strip().split())
    print(f'FlatMapped Output: {words.collect()}')

    print("Unique Words: ", words.distinct().collect())
finally:
    spark.stop()
