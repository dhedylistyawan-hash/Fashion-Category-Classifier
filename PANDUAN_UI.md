# 🎨 Panduan Menggunakan UI Fashion Classifier

## 🚀 Cara Menjalankan Aplikasi UI

### Langkah 1: Jalankan Aplikasi

```bash
python app.py
```

### Langkah 2: Buka di Browser

Aplikasi akan otomatis membuka browser di alamat:
```
http://127.0.0.1:7860
```

Jika browser tidak terbuka otomatis, buka manual alamat di atas.

### Langkah 3: Upload Gambar

1. Klik pada area "Upload Gambar Produk"
2. Pilih file gambar dari komputer Anda
3. Hasil prediksi akan muncul otomatis

## 📸 Fitur UI

### ✅ Yang Sudah Tersedia:
- **Upload Gambar** - Drag & drop atau klik untuk upload
- **Prediksi Otomatis** - Hasil muncul langsung setelah upload
- **Probabilitas Semua Kelas** - Lihat confidence untuk semua kategori
- **Interface Modern** - Desain yang user-friendly
- **Demo Mode** - Bekerja meskipun model belum dilatih

### 🎯 Kategori yang Bisa Diklasifikasi:
- **Apparel** - Pakaian (baju, celana, jacket, dll)
- **Footwear** - Sepatu, sandal, boots
- **Accessories** - Topi, kacamata, aksesoris lainnya
- **Bags** - Tas, handbag, backpack
- **Watches** - Jam tangan

## 📝 Catatan Penting

### Mode Demo vs Model Trained

**Demo Mode** (Model belum dilatih):
- Aplikasi masih bisa digunakan
- Hasil prediksi adalah simulasi
- Tampil peringatan "MODEL BELUM DILATIH"

**Model Trained**:
- Upload `fashion_classifier_model.h5` hasil pelatihan
- Prediksi menggunakan model yang sesungguhnya
- Hasil lebih akurat

### Cara Menggunakan Model yang Sudah Dilatih

1. Jalankan pelatihan model terlebih dahulu:
   ```bash
   python train_model.py
   ```

2. Setelah selesai, akan ada file `fashion_classifier_model.h5`

3. Jalankan UI:
   ```bash
   python app.py
   ```

4. Aplikasi akan otomatis menggunakan model yang sudah dilatih

## 🎨 Screenshot Fitur

### Tampilan Utama:
```
┌─────────────────────────────────────────┐
│   👕 Fashion Category Classifier        │
│   Klasifikasi Otomatis dengan AI        │
├─────────────────────────────────────────┤
│                                         │
│   ℹ️ Cara Penggunaan:                   │
│   1. Upload gambar                      │
│   2. Lihat hasil prediksi               │
│                                         │
├─────────────────────────────────────────┤
│  [Upload Area]  │  [Hasil Prediksi]    │
│                 │                       │
│  [Gambar]       │  Kategori: Apparel   │
│                 │  Confidence: 92.45%  │
│                 │                       │
│  🔍 Prediksi    │  Detail:             │
│                 │  Apparel: 92.45%     │
│                 │  Footwear: 5.12%     │
│  Status: ✅     │  ...                 │
├─────────────────────────────────────────┤
```

## 🔧 Troubleshooting

### Error: "Port already in use"
Jika port 7860 sudah digunakan:
```python
# Edit app.py, ubah port:
ui.launch(server_port=7861)  # Ganti dengan port lain
```

### Error: "Model not found"
Ini normal jika model belum dilatih. Aplikasi akan berjalan dalam mode demo.

### Browser tidak terbuka
Buka manual: `http://127.0.0.1:7860`

## 💡 Tips Penggunaan

1. **Gambar Terbaik:**
   - Gunakan gambar produk yang jelas
   - Hindari gambar blur atau terlalu gelap
   - Background polos lebih baik

2. **Format Gambar:**
   - Format yang didukung: JPG, PNG, JPEG
   - Ukuran file maksimal: 10MB (default Gradio)

3. **Hasil Prediksi:**
   - Confidence > 80% = Sangat yakin
   - Confidence 60-80% = Yakin
   - Confidence < 60% = Kurang yakin

## 🌐 Deploy Online (Opsional)

Untuk share aplikasi secara online menggunakan Gradio Share:

```python
ui.launch(share=True)  # Akan dapat URL publik
```

## 📁 File terkait

- `app.py` - Kode aplikasi UI
- `requirements.txt` - Dependencies (sudah termasuk Gradio)
- `train_model.py` - Kode pelatihan model
- `predict.py` - Fungsi prediksi standalone

## 🎉 Selamat Menggunakan!

UI siap digunakan untuk klasifikasi fashion dengan cara yang mudah dan modern!

