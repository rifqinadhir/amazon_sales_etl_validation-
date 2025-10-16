from pyspark.sql import SparkSession # Untuk membuat sesi Spark dan mengolah DataFrame
from pymongo import MongoClient # Untuk koneksi ke MongoDB
from pymongo.server_api import ServerApi # Untuk menentukan versi Server API MongoDB

# Setup Spark
spark = SparkSession.builder.appName("AmazonSalesLoad").getOrCreate()

# Baca dataset hasil transform
df = spark.read.csv("/opt/airflow/data/transform/*.csv", header=True, inferSchema=True)

# Convert seluruh DataFrame ke Pandas
pandas_df = df.toPandas()

# Convert Pandas DataFrame ke list of dict (biar bisa diinsert ke MongoDB)
data_dicts = pandas_df.to_dict(orient="records")

# MongoDB Atlas URI
uri = "mongodb+srv://mongodb:mongodb@cluster0.jeot1jl.mongodb.net/?retryWrites=true&w=majority"

# Connect ke MongoDB
client = MongoClient(uri, server_api=ServerApi('1'))

# Pilih database dan collection
db = client["amazon_sales"]
collection = db["sales_data"]

# Insert data
if data_dicts:
    collection.insert_many(data_dicts)
    print(f"Berhasil insert {len(data_dicts)} records ke MongoDB!")
else:
    print("Tidak ada data yang dimasukkan.")