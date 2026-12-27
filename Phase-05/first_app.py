
import os
import sys

# Tell Spark which Python executable to use
os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

from pyspark.sql import SparkSession

# 1. Create SparkSession
spark = (
    SparkSession.builder
    .appName("MyFirstSparkApplication")
    .master("local[*]")
    .getOrCreate()
)

print("Spark Version:", spark.version)
print("Spark Application Name:", spark.sparkContext.appName)

# 2. Create sample data
data = [
    (1, "Haresh", "India", 5000),
    (2, "Gokul", "India", 7000),
    (3, "Rithesh", "USA", 9000),
    (4, "John", "USA", 6000),
    (5, "David", "UK", 8000)
]

columns = ["id", "name", "country", "sales"]

# 3. Create DataFrame
df = spark.createDataFrame(data, columns)

# 4. Display the data
df.show()

# 5. Perform an operation
result = df.groupBy("country").sum("sales")

# 6. Display aggregated result
result.show()

# 7. Keep Spark running so we can inspect the UI
print("Spark UI:", spark.sparkContext.uiWebUrl)
input("Press ENTER to stop Spark...")
spark.stop()
