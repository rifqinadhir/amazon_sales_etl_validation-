# Mengimpor modul untuk mengatur tanggal dan waktu serta DAG dan operator Airflow untuk menjalankan task.
import datetime as dt
from datetime import timedelta

from airflow import DAG  # Modul utama untuk membuat workflow DAG di Airflow
from airflow.operators.bash_operator import BashOperator  # Operator untuk menjalankan perintah bash
from airflow.operators.python_operator import PythonOperator  # Operator untuk menjalankan fungsi atau script Python

# Default args DAG berisi konfigurasi pemilik, tanggal mulai, retry, dan delay antar percobaan.
default_args = {
    'owner': 'rifqi',
    'start_date': dt.datetime(2024, 11, 1),
    'retries': 1,
    'retry_delay': dt.timedelta(minutes=10),
}

# Mendefinisikan DAG dengan nama, jadwal, default_args, dan catchup policy.
with DAG('rifqi_nadhir_DAG',
        default_args=default_args,
        schedule_interval='10-30/10 9 * * 6',  # tiap Sabtu jam 09:10, 09:20, 09:30
        catchup=False,
        ) as dag:

    # Menjalankan script extract_sales.py untuk mengekstrak data.
    python_extract_sales = BashOperator(task_id='python_extract_sales', bash_command='sudo -u airflow python /opt/airflow/scripts/extract_sales.py')
    # Menjalankan script transform_sales.py untuk memproses dan membersihkan data.
    python_transform_sales = BashOperator(task_id='python_transform_sales', bash_command='sudo -u airflow python /opt/airflow/scripts/transform_sales.py')
    # Menjalankan script load_sales.py untuk memuat data ke target storage.
    python_load_sales = BashOperator(task_id='python_load_sales', bash_command='sudo -u airflow python /opt/airflow/scripts/load_sales.py')

# Menentukan urutan eksekusi task: extract → transform → load.    
python_extract_sales >> python_transform_sales >> python_load_sales