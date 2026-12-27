

import sys, time, math

from collections import Counter

from operator import add

path, method, workers, k, chunks_n, reducers, driver_mem = sys.argv[1:]
workers, k, chunks_n, reducers = map(int, (workers, k, chunks_n, reducers))
segments = open(path).read().split()

if method == "sequential":
    result = Counter()
    for s in segments:
        result.update(s[i:i+k] for i in range(len(s) - k + 1))
    distinct = len(result)
else:
    from pyspark.sql import SparkSession
    spark = (SparkSession.builder.master(f"local[{workers}]")
             .config("spark.driver.memory", driver_mem).getOrCreate())
    chunks = []

    for s in segments:

        size = math.ceil(len(s) / chunks_n)

        chunks += [s[i:i+size+k-1] for i in range(0, len(s), size)]
    distinct = (spark.sparkContext.parallelize(chunks, len(chunks))

                .flatMap(lambda s: Counter(s[i:i+k] for i in range(len(s)-k+1)).items())

                .reduceByKey(add, reducers).count())



time.sleep(1)  # keep memory allocated long enough to be sampled

print("DISTINCT", distinct)

