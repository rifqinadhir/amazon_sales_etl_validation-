import kagglehub # Untuk mengakses dataset dari Kaggle
import os # Untuk berinteraksi dengan sistem operasi
from pyspark.sql import SparkSession # Untuk membuat sesi Spark dan mengolah DataFrame

# Setup Spark
spark = SparkSession.builder.getOrCreate()

# Download dataset dari Kaggle
path = kagglehub.dataset_download("zahidmughal2343/amazon-sales-2025")
print("Path to dataset files:", path)

# Buat folder target
DATASET_ROOT_DIR = "/opt/airflow/data"
if not os.path.exists(DATASET_ROOT_DIR):
    os.makedirs(DATASET_ROOT_DIR)

# Copy ke folder target
os.system("cp -r {0}/* {1}".format(path, DATASET_ROOT_DIR))
print("Dataset berhasil disalin ke:", DATASET_ROOT_DIR)

# Baca CSV pakai Spark
df = spark.read.csv("/opt/airflow/data/amazon_sales_data 2025.csv", header=True, inferSchema=True)

# Simpan ulang ke raw zone
df.write.csv("/opt/airflow/data/raw/", header=True, mode="overwrite")