test = [
    "Spark runs on Hadoop, Apache Mesos, Kubernetes, standalone, or in the cloud.",
    "Spark provides high-level APIs in Java, Scala, Python and R, and an optimized engine that supports general computation graphs for data analysis.",
    "Spark also supports a rich set of higher-level tools including Spark SQL for SQL and structured data processing, MLlib for machine learning, GraphX for graph processing, and Spark Streaming.",
]

count = {} # stored in single-machine RAM (fails on TB of data)

for line in test:
    for word in line.lower().split():
        if word not in count:
            count[word] = 1
        else:
            count[word] += 1

for word, cnt in count.items():
    print(f"{word}: {cnt}")
    