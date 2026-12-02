# PackTrack: Sistem Prediksi Keterlambatan Pengiriman Paket

Aplikasi web berbasis **Streamlit** untuk memprediksi risiko keterlambatan pengiriman paket e-commerce menggunakan *Supervised Machine Learning* (Tugas Besar IF25-31020 Pembelajaran Mesin, Teknik Informatika ITERA).

## Tim Pengembang
| Nama | NIM |
|---|---|
| Muhammad Nurikhsan | 123140057 |
| Refi Ikhsanti | 123140126 |
| Choirunnisa Syawaldina | 123140136 |
| Keira Lakeisha Fachra Fuady | 123140142 |
| Aryasatya Widyatna Akbar | 123140164 |

## Sumber & Deskripsi Dataset
- **Sumber:** Kaggle — *E-Commerce Shipping Data* by Prachi Gopaldasani
- **Tautan:** https://www.kaggle.com/datasets/prachi13/customer-analytics
- **File Lokal:** [`data/e-commerce_shipping_data.csv`](data/e-commerce_shipping_data.csv)

Dataset memuat **10.999 baris** data riwayat pengiriman barang pelanggan pada platform e-commerce internasional dengan **12 kolom** (kolom `ID`, 10 fitur prediktor, dan 1 kolom target), meliputi jalur pengiriman (`Flight`, `Ship`, `Road`), blok gudang penyimpanan (`A`, `B`, `C`, `D`, `F`), tingkat kepentingan produk (`low`, `medium`, `high`), berat paket dalam gram (`Weight_in_gms`), harga produk (`Cost_of_the_Product`), besaran diskon (`Discount_offered`), jumlah komplain/panggilan CS (`Customer_care_calls`), riwayat pembelian (`Prior_purchases`), jenis kelamin (`Gender`), dan rating kepuasan (`Customer_rating`).

Variabel target adalah biner **`Reached.on.Time_Y.N`** dengan rasio kelas seimbang (~60% vs ~40%):
- `1` = Paket terlambat (*Not Reached on Time*)
- `0` = Paket tiba tepat waktu (*Reached on Time*)

## Model Machine Learning
- **Model Utama:** Random Forest Classifier
- **Model Pembanding:**
  - Decision Tree
  - Support Vector Machine (SVM)

**Alur Kerja:** Eksplorasi & training model dilakukan di **Google Colab**, lalu artefak model terlatih (`.joblib`) dan metrik evaluasi diekspor ke folder `models/` untuk digunakan oleh aplikasi Streamlit.

## Struktur Folder
```text
PackTrack/
├── data/
│   └── e-commerce_shipping_data.csv   # Dataset utama (10.999 baris, 12 kolom)
├── notebooks/                         # Notebook Google Colab untuk EDA, preprocessing, & training
├── src/                               # Modul Python pembantu untuk preprocessing & inferensi
├── models/                            # Model terlatih (.joblib), preprocessor, & hasil evaluasi
├── laporan/                           # Draf laporan PDF & aset visualisasi
└── README.md                          # Dokumentasi proyek
```
