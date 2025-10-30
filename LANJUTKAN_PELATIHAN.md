# 🚀 Panduan Melanjutkan Pelatihan (Opsional)

Jika Anda ingin melatih model di waktu yang tepat, ikuti langkah berikut:

## Opsi 1: Pelatihan Lengkap (Di Background)

Jalankan pelatihan dan biarkan berjalan di background:

```bash
python train_model.py
```

**Waktu:** 4-6 jam di CPU
**Output:** Model siap pakai dengan akurasi tinggi

## Opsi 2: Pelatihan Cepat (Subset Data)

Untuk testing cepat, edit `train_model.py` pada bagian awal:

```python
# Tambahkan setelah line 15-16
train_df = train_df.sample(frac=0.1, random_state=42).reset_index(drop=True)
test_df = test_df.sample(frac=0.1, random_state=42).reset_index(drop=True)

print(f"Data training (subset): {len(train_df)} gambar")
print(f"Data testing (subset): {len(test_df)} gambar")
```

Lalu jalankan:
```bash
python train_model.py
```

**Waktu:** ~30-60 menit di CPU
**Trade-off:** Akurasi lebih rendah

## Opsi 3: Gunakan Google Colab (GPU Gratis)

1. Upload semua file ke Google Drive
2. Buka Google Colab
3. Pilih GPU runtime (Runtime → Change runtime type → GPU)
4. Run semua skrip
5. Download model hasil pelatihan

**Waktu:** ~30-60 menit dengan GPU
**Output:** Model dengan akurasi tinggi

## Opsi 4: Download Model Pre-trained

Cari model fashion classifier pre-trained di:
- Hugging Face
- GitHub (repositori fashion classification)
- Kaggle (competitions)

## Setelah Model Selesai Dilatih

Jalankan prediksi:
```bash
python predict.py
```

Atau gunakan di aplikasi Anda:
```python
from predict import predict_fashion_item, model, class_names

# Prediksi gambar
predicted, confidence = predict_fashion_item(
    'images/15970.jpg',
    model,
    class_names
)
```

## Tips Optimasi Waktu

1. **Kurangi epochs:** Ubah dari 5 menjadi 2 untuk testing cepat
2. **Kurangi batch size:** Ubah dari 64 menjadi 128 untuk mempercepat
3. **Kurangi resolusi:** Ubah dari 224x224 menjadi 180x180
4. **Gunakan GPU:** Jika tersedia di komputer Anda

## Simpan Progress

Jika pelatihan terhenti, gunakan checkpoint:

```python
from tensorflow.keras.callbacks import ModelCheckpoint

checkpoint = ModelCheckpoint(
    'model_checkpoint.h5',
    save_best_only=True,
    monitor='val_accuracy',
    verbose=1
)

history = model.fit(
    train_generator,
    validation_data=test_generator,
    epochs=5,
    callbacks=[checkpoint]
)
```

Selamat mengembangkan proyek Anda! 🎉

