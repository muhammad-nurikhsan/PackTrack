# PackTrack: Sistem Prediksi Risiko Keterlambatan Pengiriman Paket

Aplikasi web berbasis **Streamlit** untuk memprediksi risiko keterlambatan pengiriman paket e-commerce (*SLA Delay Risk Classification & Manifest Triage*) menggunakan *Supervised Machine Learning* (Tugas Besar IF25-31020 Pembelajaran Mesin, Teknik Informatika ITERA, Kelas RA).

## Tim Pengembang
| Nama | NIM | Peran |
|---|---|---|
| Muhammad Nurikhsan | 123140057 | Preprocessing Pipeline & Feature Engineering |
| Refi Ikhsanti | 123140126 | Model Evaluation & Metrics Analysis |
| Choirunnisa Syawaldina | 123140136 | Web Platform Architecture & ML Integration |
| Keira Lakeisha Fachra Fuady | 123140142 | Model Training & Hyperparameter Tuning |
| Aryasatya Widyatna Akbar | 123140164 | Dataset Curation & Exploratory Data Analysis |

## Sumber & Deskripsi Dataset
- **Sumber:** Kaggle, *E-Commerce Shipping Data* by Prachi Gopaldasani
- **Tautan:** https://www.kaggle.com/datasets/prachi13/customer-analytics
- **File Lokal:** [`data/e-commerce_shipping_data.csv`](data/e-commerce_shipping_data.csv)

Dataset memuat **10.999 baris** data riwayat pengiriman barang pelanggan pada platform e-commerce internasional dengan **12 kolom** (kolom `ID`, 10 fitur prediktor mentah, dan 1 kolom target), meliputi jalur pengiriman (`Flight`, `Ship`, `Road`), blok gudang penyimpanan (`A`, `B`, `C`, `D`, `F`), tingkat kepentingan produk (`low`, `medium`, `high`), berat paket dalam gram (`Weight_in_gms`), harga produk (`Cost_of_the_Product`), besaran diskon (`Discount_offered`), jumlah panggilan CS (`Customer_care_calls`), riwayat pembelian (`Prior_purchases`), jenis kelamin (`Gender`), dan rating kepuasan (`Customer_rating`).

Pada tahap *feature engineering*, dibentuk 1 fitur tambahan **`Cost_per_gram = Cost_of_the_Product / Weight_in_gms`** (total **11 fitur input** ke dalam pipeline model).

Variabel target adalah biner **`Reached.on.Time_Y.N`** dengan proporsi `59,67%` vs `40,33%`:
- `1` = Paket terlambat (*Not Reached on Time*): 6.563 baris
- `0` = Paket tiba tepat waktu (*Reached on Time*): 4.436 baris

## Model Machine Learning & Hasil Evaluasi
Eksplorasi, *preprocessing*, dan *hyperparameter tuning* (`5-Fold StratifiedKFold`, metrik optimasi `f1`, split `80:20`, `random_state=42`) dilakukan di Google Colab, lalu pipeline terlatih (`.joblib`) diekspor ke folder `models/`.

| Model | Accuracy | Precision | Recall | F1-score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| **SVM Tuned** *(Linear, C=0.1153)* | **0.6718** | **0.7934** | 0.6085 | **0.6888** | **0.7491** |
| **Random Forest Tuned** *(Model Utama, 414 trees)* | 0.6623 | 0.7735 | 0.6139 | 0.6845 | 0.7323 |
| **Decision Tree Tuned** *(criterion='log_loss')* | 0.6382 | 0.7097 | **0.6664** | 0.6874 | 0.7018 |

## Fitur Aplikasi Web PackTrack
Aplikasi dibangun dengan tema **Modern Industrial (Graphite + Muted Orange)** lengkap dengan pengalih **Dark / Light Mode** dan 6 modul interaktif pada navigasi bar atas:
1. **Beranda:** Halaman utama bergaya website yang menjelaskan fungsi sistem secara ringkas bagi pengunjung baru, ringkasan eksekutif *Shipment Overview*, panduan 3 langkah kerja sistem, dan pintasan langsung ke setiap fitur.
2. **Cek Risiko Paket:** Inspeksi risiko SLA secara *real-time* untuk satu pengiriman, kartu resi digital (*Waybill*), *risk gauge*, konsensus 3 model, atribusi faktor pemicu risiko, simulasi *What-If* jalur pengiriman (`Flight`/`Ship`/`Road`), dan kurva sensitivitas diskon.
3. **Scanner Manifest:** Pemindaian massal ratusan resi gudang (sampel bawaan 120 resi atau unggah CSV sendiri + template CSV), grafik bottleneck blok gudang, kalibrasi *custom cutoff*, antrean prioritas eskalasi, dan ekspor hasil triase `.csv`.
4. **Analitik Data:** Eksplorasi EDA interaktif lintas blok gudang, moda transportasi, efek ambang diskon `>10%`, distribusi berat, `Cost_per_gram`, dan matriks korelasi.
5. **Evaluasi Model:** Benchmark 3 model, kurva ROC & Precision-Recall (`PR-AUC`), *Confusion Matrix*, *Feature Importance Random Forest*, serta simulator *decision threshold* interaktif pada 2.200 data uji.
6. **Tentang Sistem:** Diagram alur pipeline inferensi, kontrak fitur, arsip grafik hasil eksperimen Colab, dan profil tim pengembang.

## Struktur Folder
```text
PackTrack/
├── .streamlit/
│   └── config.toml                          # Konfigurasi tema gelap & tipografi native
├── data/
│   └── e-commerce_shipping_data.csv         # Dataset utama (10.999 baris, 12 kolom)
├── laporan/
│   └── assets/                              # Aset grafik EDA & evaluasi (.png)
├── models/
│   ├── random_forest_tuned_pipeline.joblib  # Pipeline Random Forest Tuned
│   ├── svm_tuned_pipeline.joblib            # Pipeline SVM Tuned
│   ├── decision_tree_tuned_pipeline.joblib  # Pipeline Decision Tree Tuned
│   ├── metadata.json                        # Kontrak fitur, target, & versi sklearn
│   ├── metrics_tuned.csv                    # Tabel metrik evaluasi test set
│   ├── cv_search_summary.csv                # Ringkasan 5-Fold CV hyperparameter tuning
│   └── feature_importance.csv               # Skor Feature Importance Random Forest
├── notebooks/
│   └── packtrack_colab.ipynb                # Notebook Google Colab EDA & training
├── src/
│   ├── preprocessing.py                     # Validasi 10 fitur & kalkulasi Cost_per_gram
│   ├── inference.py                         # Loader model, batch scanner, & simulator What-If
│   └── ui/                                  # Modul tampilan Streamlit (styles, data, 6 views)
│       ├── styles.py
│       ├── data.py
│       ├── home.py
│       ├── dispatch.py
│       ├── manifest.py
│       ├── analytics.py
│       ├── lab.py
│       └── specs.py
├── app.py                                   # Entrypoint utama Streamlit PackTrack
├── requirements.txt                         # Dependensi Python (scikit-learn==1.7.1)
├── .gitignore
└── README.md
```

## Cara Menjalankan Aplikasi Secara Lokal

> **Catatan Kompatibilitas:** Model `.joblib` dilatih menggunakan `scikit-learn==1.7.1` dan `numpy>=2.0.0`. Disarankan menggunakan *virtual environment* agar versi pustaka sesuai dengan `requirements.txt`.

### 1. Clone Repositori
```bash
git clone https://github.com/muhammad-nurikhsan/PackTrack.git
cd PackTrack
```

### 2. Buat Virtual Environment & Instal Dependensi
**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Jalankan Aplikasi Streamlit
**Windows (PowerShell, langsung tanpa perlu aktivasi script):**
```powershell
.\.venv\Scripts\streamlit.exe run app.py
```

**macOS / Linux (atau setelah aktivasi `.venv`):**
```bash
streamlit run app.py
```

Aplikasi akan berjalan secara lokal pada **`http://localhost:8501`**.
