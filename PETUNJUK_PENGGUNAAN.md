# 🎯 Petunjuk Penggunaan Proyek Fashion Classification

## 📦 Instalasi Dependencies

Jalankan perintah berikut untuk menginstall semua library yang diperlukan:

```bash
pip install -r requirements.txt
```

**Daftar library yang terinstall:**
- tensorflow==2.20.0
- pandas
- scikit-learn
- matplotlib
- opencv-python
- numpy
- pillow

## 📊 Langkah 1: Eksplorasi & Persiapan Data

Jalankan skrip untuk:
- Membaca dan mengeksplorasi data dari styles.csv
- Menampilkan 10 kategori paling umum
- Filter 5 kategori: Apparel, Footwear, Accessories, Bags, Watches
- Membuat kolom image_path
- Membagi data menjadi training (80%) dan testing (20%)

```bash
python exploration.py
```

**Output yang dihasilkan:**
- `train_df.csv` - Data training (33,512 gambar)
- `test_df.csv` - Data testing (8,378 gambar)
- `top_10_categories.png` - Visualisasi 10 kategori

**Distribusi Data:**
```
Apparel         : 21,397 gambar
Footwear        : 9,219 gambar
Accessories     : 5,677 gambar
Bags            : 3,055 gambar
Watches         : 2,542 gambar
```

## 🤖 Langkah 2: Melatih Model CNN

Jalankan pelatihan model dengan Transfer Learning VGG16:

```bash
python train_model.py
```

**Proses yang dilakukan:**
1. Membangun model VGG16 sebagai base model
2. Menambahkan custom head (Flatten, Dense 512, Dropout 0.5, Dense 5)
3. Menyiapkan ImageDataGenerator dengan augmentasi
4. Melatih model selama 10 epochs
5. Menyimpan model dan plot training history

**Output yang dihasilkan:**
- `fashion_classifier_model.h5` - Model yang sudah dilatih (~500MB)
- `training_history.png` - Grafik akurasi dan loss

**Waktu pelatihan:** ~30-60 menit (tergantung spesifikasi komputer)

## 🔍 Langkah 3: Uji Prediksi

Test model dengan gambar baru:

```bash
python predict.py
```

**Fungsi prediksi:**
```python
from predict import predict_fashion_item, model, class_names

# Prediksi satu gambar
predicted_class, confidence = predict_fashion_item(
    'images/15970.jpg', 
    model, 
    class_names
)
```

**Output contoh:**
```
Gambar: images/15970.jpg
Prediksi: Apparel
Keyakinan: 92.45%

Probabilitas Semua Kelas:
  Apparel: 92.45%
  Footwear: 5.12%
  Accessories: 1.98%
  Bags: 0.32%
  Watches: 0.13%
```

## 📁 Struktur File Proyek

```
FashionProject/
├── images/                          # Folder gambar (25,750 files)
├── styles.csv                       # Data metadata (44,424 records)
├── requirements.txt                 # Dependencies
├── exploration.py                   # Skrip EDA dan persiapan data
├── train_model.py                   # Skrip pelatihan model
├── predict.py                       # Skrip prediksi
├── README.md                        # Dokumentasi proyek
├── PETUNJUK_PENGGUNAAN.md          # File ini
│
├── Outputs/                         # Hasil eksekusi
│   ├── train_df.csv
│   ├── test_df.csv
│   ├── fashion_classifier_model.h5
│   ├── top_10_categories.png
│   └── training_history.png
```

## 🎯 Kategori yang Diklasifikasi

Model mengklasifikasi 5 kategori fashion:

1. **Apparel** (Pakaian) - 21,397 gambar
2. **Footwear** (Sepatu/Sandal) - 9,219 gambar
3. **Accessories** (Aksesoris) - 5,677 gambar
4. **Bags** (Tas) - 3,055 gambar
5. **Watches** (Jam Tangan) - 2,542 gambar

## ⚙️ Spesifikasi Model

- **Arsitektur:** Transfer Learning VGG16
- **Base Model:** VGG16 pre-trained dengan ImageNet
- **Custom Head:** Flatten → Dense(512, relu) → Dropout(0.5) → Dense(5, softmax)
- **Input Size:** 224x224 pixels
- **Batch Size:** 32
- **Epochs:** 10
- **Optimizer:** Adam (learning_rate=0.0001)
- **Loss:** categorical_crossentropy

## 🔧 Data Augmentation

Pada data training:
- Rescale: 1./255
- Rotation range: 20°
- Horizontal flip: True
- Zoom range: 0.2
- Width/Height shift: 0.1
- Shear range: 0.1

## 📝 Troubleshooting

### Error: "No module named 'tensorflow'"
```bash
pip install tensorflow==2.20.0
```

### Error: Gambar tidak ditemukan
- Pastikan kolom `id` di styles.csv sesuai dengan nama file gambar
- Contoh: id = 15970 → images/15970.jpg

### RAM tidak cukup
- Kurangi `batch_size` di train_model.py dari 32 menjadi 16 atau 8

### Model terlalu lama dilatih
- Kurangi jumlah epochs dari 10 menjadi 5
- Gunakan GPU jika tersedia

### Plot tidak muncul
- Plot otomatis tersimpan sebagai file PNG
- Check file training_history.png dan top_10_categories.png

## 📈 Hasil yang Diharapkan

- **Akurasi Training:** ~85-95%
- **Akurasi Validation:** ~80-90%
- **Model Size:** ~500MB
- **Waktu Pelatihan:** 30-60 menit (CPU)

## 🚀 Tips Optimalisasi

1. **Untuk Akurasi Lebih Baik:**
   - Tambah jumlah epochs (15-20)
   - Kurangi learning rate
   - Tambah lapisan Dense di custom head

2. **Untuk Pelatihan Lebih Cepat:**
   - Kurangi batch_size
   - Kurangi image size (180x180)
   - Gunakan GPU

3. **Untuk Model Lebih Kecil:**
   - Fine-tune hanya beberapa layer terakhir
   - Gunakan model yang lebih kecil (MobileNet)

## 📚 Referensi

- Dataset: [Fashion Product Images Dataset - Kaggle](https://www.kaggle.com/datasets/paramaggarwal/fashion-product-images-dataset)
- Framework: TensorFlow/Keras
- Transfer Learning: VGG16 (ImageNet weights)

## ✅ Checklist Selesai

- [x] Install dependencies
- [x] Eksplorasi data (exploration.py)
- [x] Filter 5 kategori
- [x] Bagi data training/testing
- [x] Bangun model VGG16
- [x] Latih model (train_model.py)
- [x] Plot evaluasi
- [x] Fungsi prediksi (predict.py)

**Status: Pelatihan model sedang berjalan di background** ⏳

