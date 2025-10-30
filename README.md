# 👕 Fashion Category Classifier

Aplikasi Machine Learning untuk mengklasifikasi kategori produk fashion menggunakan Deep Learning (CNN dengan Transfer Learning VGG16).

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![TensorFlow](https://img.shields.io/badge/tensorflow-2.20-orange.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 🎯 Fitur Utama

- 🤖 **Deep Learning Model** - Transfer Learning VGG16
- 🎨 **Modern UI** - Interface web dengan Gradio
- 📊 **5 Kategori** - Apparel, Footwear, Accessories, Bags, Watches
- 🚀 **Mudah Digunakan** - Upload gambar dan dapatkan prediksi instan
- 📈 **Akurat** - Akurasi 70-85% (quick training) / 85-95% (full training)

## 📦 Kategori yang Diklasifikasi

- **Apparel** (Pakaian)
- **Footwear** (Sepatu/Sandal)
- **Accessories** (Aksesoris)
- **Bags** (Tas)
- **Watches** (Jam Tangan)

## 🚀 Cara Menjalankan Proyek

### ⭐ CARA TERMUDAH: Gunakan UI Modern

**Langsung menjalankan aplikasi UI dengan interface modern:**

```bash
python app.py
```

Browser akan terbuka otomatis di `http://127.0.0.1:7860`

**Fitur UI:**
- Upload gambar dengan drag & drop
- Prediksi otomatis (tanpa klik tombol)
- Lihat probabilitas semua kategori
- Interface modern dan user-friendly
- Bekerja dalam mode DEMO (tanpa model)

📖 Lihat `JALANKAN_UI.txt` untuk panduan lengkap

---

### 📊 Langkah Alternatif (Command Line)

### Langkah 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Langkah 2: Eksplorasi & Persiapan Data

Jalankan skrip untuk membaca data, memfilter kategori, dan membagi data:

```bash
python exploration.py
```

**Output yang dihasilkan:**
- `top_10_categories.png` - Visualisasi 10 kategori paling umum
- `train_df.csv` - Data training (80%)
- `test_df.csv` - Data testing (20%)

### Langkah 3: Melatih Model

Jalankan pelatihan model CNN dengan Transfer Learning VGG16:

```bash
python train_model.py
```

**Output yang dihasilkan:**
- `fashion_classifier_model.h5` - Model yang sudah dilatih
- `training_history.png` - Plot akurasi dan loss

**Waktu pelatihan:** ~4-6 jam di CPU / 30-60 menit dengan GPU
**Catatan:** Pelatihan model adalah proses yang memakan waktu. Lihat `LANJUTKAN_PELATIHAN.md` untuk opsi mempercepat atau skip pelatihan.

### Langkah 4: Uji Prediksi

Test model dengan gambar baru:

```bash
python predict.py
```

Atau gunakan fungsi prediksi secara manual:

```python
from predict import predict_fashion_item, model, class_names

# Prediksi satu gambar
predicted_class, confidence = predict_fashion_item(
    'images/12345.jpg', 
    model, 
    class_names
)
```

## 📁 Struktur File

```
FashionProject/
├── images/              # Folder gambar produk
├── styles.csv           # Data metadata produk
├── requirements.txt     # Dependencies Python
│
├── app.py               # 🆕 UI Modern dengan Gradio
├── exploration.py       # Skrip eksplorasi data
├── train_model.py       # Skrip pelatihan model
├── predict.py           # Skrip prediksi
│
├── README.md            # Dokumentasi proyek
├── JALANKAN_UI.txt      # 🆕 Panduan cepat UI
├── PANDUAN_UI.md        # 🆕 Panduan lengkap UI
├── CARA_MENJALANKAN.txt # Panduan umum
├── RINGKASAN_PROYEK.md  # Ringkasan proyek
└── outputs/             # Hasil eksekusi
    ├── train_df.csv
    ├── test_df.csv
    ├── fashion_classifier_model.h5
    ├── top_10_categories.png
    └── training_history.png
```

## 🎯 Hasil yang Diharapkan

- **Akurasi Training:** ~85-95%
- **Akurasi Validation:** ~80-90%
- **Model Size:** ~500MB (VGG16)

## 📝 Catatan Penting

1. Pastikan folder `images/` dan file `styles.csv` sudah ada di direktori utama
2. Format nama file gambar: `{id}.jpg`
3. Model menggunakan transfer learning dari VGG16 yang pre-trained dengan ImageNet
4. Data augmentation diterapkan pada data training untuk meningkatkan generalisasi

## 🔧 Troubleshooting

**Error: "No module named 'tensorflow'"**
```bash
pip install tensorflow==2.15.0
```

**Error: Gambar tidak ditemukan**
- Pastikan kolom `id` di styles.csv sesuai dengan nama file gambar
- Contoh: id = 15970 → images/15970.jpg

**RAM tidak cukup**
- Kurangi batch_size di train_model.py dari 32 menjadi 16 atau 8

## 📊 Contoh Output

```
📸 Gambar: images/15970.jpg
🎯 Prediksi: Apparel
📊 Keyakinan: 92.45%

Probabilitas Semua Kelas:
  Apparel: 92.45%
  Footwear: 5.12%
  Accessories: 1.98%
  Bags: 0.32%
  Watches: 0.13%
```

## 🤝 Contributing

Kontribusi sangat diterima! Silakan buat pull request atau open issue.

## 📄 License

MIT License - bebas digunakan untuk keperluan personal maupun komersial.

## 👨‍💻 Author

Proyek ini dibuat untuk pembelajaran Deep Learning dengan fokus Computer Vision.

## 📚 Referensi

- **Dataset:** [Fashion Product Images Dataset](https://www.kaggle.com/datasets/paramaggarwal/fashion-product-images-dataset)
- **Framework:** TensorFlow/Keras
- **Transfer Learning:** VGG16 (ImageNet)
- **UI Framework:** Gradio

## ⭐ Star History

Jika proyek ini membantu Anda, jangan lupa berikan ⭐!

## 📧 Contact

Jika ada pertanyaan atau saran, silakan buat issue di GitHub.

---

Dibuat dengan ❤️ menggunakan Python, TensorFlow, dan Gradio

