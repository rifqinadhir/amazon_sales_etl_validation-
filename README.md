# **Amazon Sales ETL Pipeline and Data Quality Validation**

---

## Overview
Project ini bertujuan untuk mengotomatisasi pengolahan data penjualan Amazon menggunakan PySpark, Python, dan MongoDB. Data mentah dari file CSV diekstrak, dibersihkan, dan ditransformasi agar lebih rapi. Setelah itu, data dimasukkan ke dalam MongoDB untuk memudahkan analisis, pelaporan, dan pembuatan strategi bisnis berbasis data. Dengan pipeline ini, data mentah yang awalnya tersebar menjadi terstruktur dan siap digunakan.

---

## File Description
- amazon_sales_data.csv: File dataset transaksi Amazon.
- extract_sales.py: Script untuk mengekstrak data dari CSV.
- transform_sales.py: Script untuk membersihkan dan memproses data.
- load_sales.py: Script untuk memuat data ke MongoDB.
- amazon_sales_etl_dag.py: File DAG Airflow untuk menjalankan proses ETL secara otomatis sesuai jadwal.
- great_expectations.ipynb: Notebook yang digunakan untuk melakukan validasi kualitas data dengan Great Expectations.
- graph airflow1: Screenshot tampilan graph DAG Airflow (tampilan pertama).
- graph airflow2: Screenshot tampilan graph DAG Airflow (tampilan kedua). 

---

## ETL Steps (Extract - Transform – Load)
1. Extract (Mengambil Data)
- Membuat Spark Session.
- Membaca dataset CSV dari folder lokal atau hasil download Kaggle.
- Menampilkan struktur dan kolom untuk memahami isi dataset.
2. Transform (Mengolah Data)
- Membersihkan kolom: mengganti spasi dengan underscore, ubah tipe kolom Date ke format datetime.
- Validasi data menggunakan Great Expectations:
- Order_ID unik
- Quantity positif
- Price positif
- Payment_Method termasuk dalam daftar yang diperbolehkan
- Customer_Name tidak kosong
- Date valid dan tidak di masa depan
- Jumlah kategori unik masuk akal (1–20)
- Menyimpan hasil transformasi ke folder transform/ untuk siap dimuat.
3. Load (Memasukkan ke MongoDB)
- Konversi dataset PySpark ke Pandas, lalu ke list of dictionary.
- Koneksi ke MongoDB Atlas.
- Memasukkan seluruh data ke collection sales_data pada database amazon_sales.

---

## Airflow Automation
- DAG Airflow menjalankan pipeline ETL secara otomatis:
	1.	python_extract_sales → mengekstrak data dari CSV
	2.	python_transform_sales → membersihkan & transformasi data
	3.	python_load_sales → memuat data ke MongoDB
- Urutan eksekusi: Extract → Transform → Load
- Jadwal dijalankan setiap Sabtu pukul 09:10, 09:20, dan 09:30.

---

## Result
- Data mentah berhasil dibersihkan dan divalidasi.
- Dataset tersimpan di MongoDB siap digunakan untuk analisis.
- Struktur data mendukung pembuatan laporan, dashboard, dan query analitik (misal: penjualan per kategori, metode pembayaran populer, tren pembelian pelanggan).

---

## Business Impact
- Data terstruktur dan konsisten.
- Mempercepat pengambilan keputusan berbasis data.
- Mendukung analisis penjualan, strategi marketing, dan manajemen inventory.

---

## Tools & Technologies
- Python & Pandas (Data cleaning & validation)
- PySpark (ETL dan big data processing)
- MongoDB (Penyimpanan data)
- Great Expectations (Data quality validation)
- Airflow (Automasi workflow ETL)
- KaggleHub (Download dataset)

---

👤 Author  
Rifqi Nadhir Aziz
