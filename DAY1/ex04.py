from pyspark.sql import SparkSession

"""
Lazy Transformation VS Eager Transformation
Lazy Transformation: In lazy transformation, the execution of the transformation is deferred until an action is called. This means that the transformation is not executed immediately, but rather it is recorded in a lineage graph. When an action is called, Spark will optimize the execution plan and execute the transformations in a single pass. This allows Spark to optimize the execution plan and reduce the amount of data that needs to be shuffled across the network. Examples of lazy transformations include map, filter, and flatMap.
Eager Transformation: In eager transformation, the execution of the transformation is immediate and the result is returned to the driver program. This means that the transformation is executed immediately and the result is returned to the driver program. Eager transformations are typically used for small datasets that can fit in memory. Examples of eager transformations include collect, count, and reduce.    
"""

