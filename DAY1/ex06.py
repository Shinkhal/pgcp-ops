from pyspark.sql import SparkSession

# map reducer

spark = SparkSession.builder.master("local[*]").appName("MapReducer").getOrCreate()
sc = spark.sparkContext
sc.setLogLevel("WARN")

lines = sc.parallelize(
    open('data.txt', encoding='utf-8').readlines(), numSlices=2
)


word_counts = (
    lines.flatMap(lambda line: line.strip().lower().split())
    .map(lambda word: (word, 1))
    .reduceByKey(lambda a, b: a + b)
)

word_count_list = word_counts.collect()
for word, freq in sorted(word_count_list):
    print(f"{word} --> {freq}")

df = word_counts.toDF()
df.sort('_2').show()

