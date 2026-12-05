# Databricks notebook source

# COMMAND ----------

# MAGIC %md
# MAGIC # Sample notebook
# MAGIC Confirms the bundle deployed correctly and the cluster can run Spark.

# COMMAND ----------

import sys
print(f"Python version: {sys.version}")

# COMMAND ----------

data = [("Alice", 25), ("Bob", 30), ("Charlie", 35)]
df = spark.createDataFrame(data, ["name", "age"])
df.display()
