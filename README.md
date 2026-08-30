# Air Quality Analysis

Projek ini bertujuan untuk menganalisis kualitas udara di Beijing berdasarkan data pengukuran dari beberapa stasiun pemantauan.

Analisis berfokus pada konsentrasi PM2.5 serta pola kualitas udara berdasarkan lokasi, waktu, temperatur, kecepatan angin, dan polutan lainnya.

Hasil analisis kemudian divisualisasikan melalui dashboard interaktif menggunakan Streamlit.


## Pertanyaan Analisis

Analisis dilakukan untuk menjawab beberapa pertanyaan berikut:

1. Stasiun pemantauan mana yang perlu menjadi prioritas berdasarkan rata-rata konsentrasi PM2.5 tertinggi selama periode Maret 2013 hingga Februari 2017?
2. Pada jam berapa konsentrasi PM2.5 mencapai tingkat tertinggi sehingga dapat menjadi periode prioritas pemantauan kualitas udara selama Maret 2013 hingga Februari 2017?
3. Pada kelompok temperatur mana pemantauan PM2.5 perlu lebih diperhatikan berdasarkan rata-rata konsentrasi tertinggi selama periode Maret 2013 hingga Februari 2017?
4. Pada kelompok kecepatan angin mana pemantauan PM2.5 perlu lebih diperhatikan berdasarkan rata-rata konsentrasi tertinggi selama periode Maret 2013 hingga Februari 2017?
5. Polutan apa yang perlu menjadi prioritas pemantauan pada masing-masing stasiun berdasarkan konsentrasi relatifnya selama periode Maret 2013 hingga Februari 2017?


## Tahapan Analisis

Tahapan analisis yang dilakukan dalam projek ini meliputi:

1. **Data Loading**  
   Membaca dan menggabungkan data kualitas udara dari beberapa file CSV.

2. **Data Cleaning**  
   Melakukan pemeriksaan terhadap data dan menangani data yang diperlukan untuk proses analisis.

3. **Exploratory Data Analysis (EDA)**  
   Mengeksplorasi karakteristik data dan melihat pola konsentrasi berbagai polutan.

4. **Analisis PM2.5 Berdasarkan Stasiun**  
   Menghitung rata-rata PM2.5 pada setiap stasiun pemantauan.

5. **Analisis PM2.5 Berdasarkan Waktu**  
   Menganalisis rata-rata PM2.5 berdasarkan jam pengukuran.

6. **Analisis PM2.5 Berdasarkan Temperatur**  
   Mengelompokkan temperatur menggunakan teknik *binning* dan membandingkan rata-rata PM2.5 pada setiap kelompok.

7. **Analisis PM2.5 Berdasarkan Kecepatan Angin**  
   Mengelompokkan kecepatan angin dan membandingkan rata-rata PM2.5 pada setiap kelompok.

8. **Perbandingan Konsentrasi Polutan**  
   Membandingkan konsentrasi relatif PM2.5, PM10, SO2, NO2, CO, dan O3 antarstasiun.

## Analisis Geospasial

Analisis geospasial dilakukan untuk melihat distribusi rata-rata konsentrasi PM2.5 berdasarkan lokasi geografis setiap stasiun pemantauan.

Data latitude dan longitude setiap stasiun digunakan untuk membuat objek geografis menggunakan GeoPandas.

Hasil analisis kemudian divisualisasikan berdasarkan posisi geografis stasiun, dengan warna yang menunjukkan rata-rata konsentrasi PM2.5.

Analisis ini membantu melihat variasi konsentrasi PM2.5 berdasarkan lokasi monitoring station.

## Dashboard

Dashboard interaktif dibuat menggunakan Streamlit untuk memudahkan eksplorasi hasil analisis.

Fitur yang tersedia:

- Filter berdasarkan Station
- Filter berdasarkan Year
- Filter berdasarkan Month
- Rata-rata PM2.5
- Rata-rata PM10
- Rata-rata NO₂
- Rata-rata O₃
- PM2.5 berdasarkan stasiun
- PM2.5 berdasarkan jam
- PM2.5 berdasarkan kelompok temperatur
- PM2.5 berdasarkan kelompok kecepatan angin
- Perbandingan relatif berbagai polutan
- Analisis geospasial
- Key Findings

### Dashboard Online

[**Buka Dashboard Air Quality**](https://air-quality-dicoding-afwan.streamlit.app/)


## Dataset

Dataset yang digunakan merupakan data kualitas udara dari beberapa stasiun pemantauan di Beijing.

Beberapa variabel utama yang digunakan:

| Variabel | Deskripsi |
|---|---|
| `PM2.5` | Konsentrasi partikulat PM2.5 |
| `PM10` | Konsentrasi partikulat PM10 |
| `SO2` | Konsentrasi sulfur dioksida |
| `NO2` | Konsentrasi nitrogen dioksida |
| `CO` | Konsentrasi karbon monoksida |
| `O3` | Konsentrasi ozon |
| `TEMP` | Temperatur |
| `WSPM` | Kecepatan angin |
| `station` | Nama stasiun pemantauan |
| `year` | Tahun pengukuran |
| `month` | Bulan pengukuran |
| `hour` | Jam pengukuran |

---

## Struktur Projek

```text
airquality/
├── Dashboard/
│   └── dashboard.py
│
├── air-quality-data/
│   ├── air-quality-aotizhongxin.csv
│   ├── air-quality-changping.csv
│   ├── air-quality-dingling.csv
│   ├── air-quality-dongsi.csv
│   ├── air-quality-guanyuan.csv
│   ├── air-quality-huairou.csv
│   ├── air-quality-nongzhanguan.csv
│   ├── air-quality-shunyi.csv
│   ├── air-quality-tiantan.csv
│   ├── air-quality-wanliu.csv
│   └── air-quality-wanshouxigong.csv
│
├── Proyek_Analisis_Data.ipynb
├── README.md
├── requirements.txt
└── url.txt
```


## Menjalankan Dashboard Secara Local
### 1. Clone Repository

Clone repository GitHub:

```bash
git clone https://github.com/Afwanms/AirQuality
```

### 2. Membuat Virtual Environment
```bash
python -m venv .venv
```

Aktifkan virtual environment pada Windows:
```bash
.venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Menjalankan Dashboard
```bash
streamlit run Dashboard/dashboard.py
```

## Deployment
Dashboard telah di-deploy menggunakan Streamlit Community Cloud.

Live Dashboard:
https://air-quality-dicoding-afwan.streamlit.app/

## Teknologi yang Digunakan
- Python — bahasa pemrograman utama
- Pandas — manipulasi dan analisis data
- NumPy — operasi numerik
- Matplotlib — visualisasi data
- GeoPandas — analisis data geospasial
- Streamlit — pembuatan dashboard interaktif
- Jupyter Notebook — eksplorasi dan analisis data