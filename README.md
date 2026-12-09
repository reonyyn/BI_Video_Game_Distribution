# PENERAPAN DATA QUALITY ASSESSMENT PADA SISTEM BUSINESS INTELLIGENCE UNTUK ANALISIS PENJUALAN VIDEO GAME

Repository ini merupakan dokumentasi proyek UAS Business Intelligence yang berfokus pada implementasi Data Warehouse dan Dashboard Business Intelligence untuk menganalisis data penjualan video game dengan pendekatan Data Governance.
Proyek ini menggunakan dataset Video Game Sales (VGSales) sebagai sumber data utama. Data diproses melalui tahapan preprocessing dan ETL, disimpan ke dalam Data Warehouse berbasis PostgreSQL, kemudian disajikan melalui dashboard interaktif berbasis web.

## Tujuan Proyek
1. Melakukan inspeksi dan preprocessing dataset penjualan video game.
2. Membangun proses ETL menggunakan Python dan Pandas.
3. Mengimplementasikan Data Warehouse menggunakan PostgreSQL.
4. Merancang tabel dimensi dan fakta untuk mendukung analisis penjualan.
5. Menerapkan pemeriksaan kualitas data berdasarkan pendekatan Data Governance.
6. Mengembangkan dashboard Business Intelligence untuk menyajikan informasi penjualan secara visual.

## Teknologi yang Digunakan
| Python | Implementasi preprocessing dan ETL |
| Pandas | Pengolahan dan pembersihan dataset |
| PostgreSQL | Penyimpanan Data Warehouse |
| pgAdmin | Administrasi dan pengelolaan database |
| HTML | Struktur dashboard |
| CSS | Tampilan dashboard |
| JavaScript | Interaktivitas dashboard |
| Chart.js | Visualisasi data |

## Struktur Repository
BI_Video_Game_Distribution/
│
├── backup/
│   └── vgsales_dw_backup.sql
│
├── dashboard/
│   └── index.html
│
├── database/
│   ├── schema.sql
│   └── vgsales_dw.sql
│
├── dataset/
│   ├── processed/
│   │   ├── .gitkeep
│   │   ├── staging.sql
│   │   └── vgsales_clean.sql
│   │
│   └── raw/
│       ├── .gitkeep
│       ├── vgsales.csv.xlsx
│       └── ~$vgsales.csv.xlsx
│
├── etl/
│   ├── extract.py
│   ├── load_raw.py
│   ├── transform.py
│   ├── load_clean.py
│   ├── load_dimension.py
│   ├── load_fact.py
│   ├── validation.py
│   └── pipeline.py
│
├── preprocessing/
│   ├── inspect_data.py
│   └── preprocessing.py
│
├── staging/
│   ├── staging_steam_raw.sql
│   └── staging_vgsales_raw.sql
│
├── .gitignore
├── Link Repository GitHub.txt
├── README.md
└── requirements.txt

### Deskripsi Direktori
| Direktori/File | Deskripsi |
| `backup/` | Menyimpan file backup database PostgreSQL. |
| `dashboard/` | Berisi dashboard interaktif berbasis HTML. |
| `database/` | Menyimpan SQL untuk struktur dan database data warehouse. |
| `dataset/raw/` | Menyimpan dataset sumber sebelum preprocessing. |
| `dataset/processed/` | Menyimpan hasil pengolahan dataset dan file SQL terkait data hasil pemrosesan. |
| `etl/` | Berisi script Python untuk proses Extract, Transform, Load, dan validasi data. |
| `preprocessing/` | Berisi script pemeriksaan awal dan preprocessing dataset. |
| `staging/` | Menyimpan file SQL untuk tabel staging VGSales dan data tambahan Steam. |
| `requirements.txt` | Daftar library Python yang dibutuhkan proyek. |
| `.gitignore` | Mengatur file dan folder yang tidak disertakan dalam Git. |

## Sumber Dataset
Dataset utama yang digunakan adalah **Video Game Sales (VGSales)** yang diperoleh dari sumber data sekunder.
Dataset memiliki 16.598 baris dan 11 kolom, yaitu:
| Rank | Peringkat penjualan |
| Name | Nama video game |
| Platform | Platform permainan |
| Year | Tahun rilis game |
| Genre | Genre permainan |
| Publisher | Penerbit game |
| NA_Sales | Estimasi penjualan Amerika Utara |
| EU_Sales | Estimasi penjualan Eropa |
| JP_Sales | Estimasi penjualan Jepang |
| Other_Sales | Estimasi penjualan wilayah lainnya |
| Global_Sales | Estimasi total penjualan global |
Metadata tambahan dari Steam Store API digunakan sebagai sumber pengayaan informasi game, seperti Steam App ID, developer, dan tanggal rilis, sesuai data yang berhasil dicocokkan.

## Tahapan Implementasi
### 1. Data Inspection dan Preprocessing

Tahap ini dilakukan untuk memahami kondisi dataset dan mempersiapkan data sebelum proses ETL.
Aktivitas meliputi:
- Memeriksa struktur dan tipe data.
- Mengidentifikasi nilai kosong.
- Memeriksa data duplikat.
- Membersihkan spasi pada kolom teks.
- Menyesuaikan tipe data.
- Memvalidasi nilai tahun dan penjualan.
- Memberikan status validasi terhadap data.

### 2. Extract, Transform, Load (ETL)
Proses ETL diimplementasikan menggunakan Python dan Pandas.
Tahapan ETL meliputi:
- **Extract:** mengambil dataset sumber.
- **Load Raw:** memuat data awal ke Raw Staging.
- **Transform:** membersihkan dan menyesuaikan struktur data.
- **Load Clean:** memuat data hasil transformasi ke Clean Staging.
- **Load Dimension:** mengisi tabel dimensi.
- **Load Fact:** mengisi tabel fakta.
- **Validation:** memeriksa hasil pemuatan dan kualitas data.

### 3. Data Warehouse
Data Warehouse dibangun menggunakan PostgreSQL dengan pendekatan dimensional modeling.
Schema database yang digunakan:
- `staging`: menyimpan data mentah.
- `clean`: menyimpan data yang telah dibersihkan.
- `dwh`: menyimpan tabel dimensi dan fakta.

Tabel dimensi:
- `DimGame`
- `DimPlatform`
- `DimGenre`
- `DimPublisher`
- `DimReleaseYear`
- `DimRegion`

Tabel fakta:
- `FactPlatformSales`
- `FactGenreSales`
- `FactRegionalSales`
- `FactYearlySales`
- `FactGameSalesSummary`

Model dimensional digunakan untuk mendukung analisis berdasarkan game, platform, genre, publisher, tahun rilis, dan wilayah penjualan.

### 4. Data Governance dan Data Quality
Pemeriksaan kualitas data dilakukan berdasarkan lima aspek:
| Completeness | Memeriksa kelengkapan data dan nilai kosong. |
| Consistency | Memeriksa konsistensi format dan nilai antar data. |
| Validity | Memeriksa kesesuaian data dengan aturan yang ditetapkan. |
| Accuracy | Mengevaluasi kesesuaian data terhadap sumber yang tersedia. |
| Data Lineage | Mendokumentasikan asal dan alur perpindahan data. |
Hasil pemeriksaan digunakan untuk mendokumentasikan kualitas dataset dan mendukung keandalan informasi dalam Data Warehouse.

### 5. Dashboard Business Intelligence
Dashboard dikembangkan menggunakan HTML, CSS, JavaScript, dan Chart.js.
Dashboard menyediakan lima bagian analisis:
1. **Ringkasan Penjualan:** menampilkan indikator utama penjualan video game.
2. **Tren Platform:** membandingkan performa penjualan berdasarkan platform.
3. **Performa Genre:** menganalisis penjualan berdasarkan genre.
4. **Pasar Regional:** membandingkan penjualan antarwilayah.
5. **Penerbit & Produk:** menyajikan analisis berdasarkan publisher dan game.
Dashboard juga menyediakan filter tahun, era, genre, dan platform untuk membantu eksplorasi data.

## Persiapan dan Instalasi
### 1. Clone Repository
```bash
git clone < https://github.com/reonyyn/BI_Video_Game_Distribution >
cd Implementasi-Data-Warehouse-BI
```

### 2. Membuat Virtual Environment
```bash
python -m venv venv
```

Aktifkan virtual environment pada Windows:
```bash
venv\Scripts\activate
```

### 3. Instalasi Dependensi
```bash
pip install -r requirements.txt
```

### 4. Konfigurasi Database
1. Buat database PostgreSQL.
2. Siapkan konfigurasi koneksi database.
3. Salin file contoh konfigurasi jika tersedia.
4. Jalankan SQL untuk membuat schema, tabel dimensi, tabel fakta, dan relasi.
5. Sesuaikan koneksi database pada script ETL.
Jangan menyimpan password atau kredensial database di repository publik.

## Menjalankan Proyek
Perintah untuk menjalankan setiap tahapan disesuaikan dengan konfigurasi akhir proyek.

Contoh menjalankan inspeksi dan preprocessing:
```bash
python preprocessing/inspect_data.py
python preprocessing/preprocessing.py
```

Contoh menjalankan pipeline ETL:
```bash
python etl/pipeline.py
```

Dashboard dapat dibuka melalui browser dengan menjalankan file `dashboard/index.html`

## Batasan dan Catatan Analisis
1. VGSales merupakan dataset sekunder yang berisi estimasi penjualan dalam juta unit, bukan pendapatan atau keuntungan perusahaan.
2. Kolom `Year` menunjukkan tahun rilis game, bukan tahun transaksi penjualan.
3. `Global_Sales` merupakan estimasi total penjualan global sehingga tidak boleh dijumlahkan kembali dengan seluruh penjualan regional.
4. Terdapat data tahun rilis yang kosong sehingga analisis berdasarkan tahun hanya mencakup data dengan tahun yang tersedia.
5. Metadata Steam hanya digunakan untuk game yang berhasil dicocokkan. Tidak seluruh judul dalam VGSales memiliki pasangan metadata Steam.
6. Publisher dan developer merupakan atribut yang berbeda dan tidak boleh dianggap sebagai informasi yang sama.
7. Hasil analisis mengikuti keterbatasan dan kualitas sumber data yang digunakan.

## Keamanan Repository
Untuk menjaga keamanan informasi:
- Jangan mengunggah password database.
- Jangan mengunggah API key atau access token.
- Jangan mengunggah file `.env`.
- Gunakan `database.example.env` sebagai contoh konfigurasi tanpa kredensial rahasia.
- Jangan menyimpan log yang berisi informasi sensitif.
- Gunakan hak akses database sesuai kebutuhan.

## Status Proyek
Repository ini digunakan sebagai dokumentasi implementasi proyek UAS Business Intelligence.