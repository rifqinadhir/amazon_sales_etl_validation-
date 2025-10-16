from pyspark.sql import SparkSession # Untuk membuat sesi Spark dan mengolah DataFrame
from pyspark.sql.functions import col, to_date, current_timestamp # Untuk manipulasi kolom dan tanggal di DataFrame

# Setup Spark
spark = SparkSession.builder.getOrCreate()

# Baca dataset hasil extract
df = spark.read.csv("/opt/airflow/data/amazon_sales_data 2025.csv", header=True, inferSchema=True)

# Rename kolom spasi -> underscore
for col_name in df.columns:
    new_col_name = col_name.strip().replace(" ", "_")
    if new_col_name != col_name:
        df = df.withColumnRenamed(col_name, new_col_name)

# Jika ada kolom 'date', ubah ke DateType
if "date" in df.columns:
    df = df.withColumn("date", to_date(col("date"), "MM/dd/yyyy"))

# Simpan hasil transform ke folder target
df.write.csv("/opt/airflow/data/transform/", header=True, mode="overwrite")