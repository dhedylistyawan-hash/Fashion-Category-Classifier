"""
Versi PELATIHAN CEPAT dengan subset data kecil
Waktu: ~30-60 menit di CPU
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras.applications import VGG16
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Flatten, Dense, Dropout
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.optimizers import Adam

print("=" * 60)
print("PELATIHAN CEPAT MODEL FASHION CLASSIFIER")
print("Menggunakan subset 15% data untuk mempercepat")
print("=" * 60)

# Load data yang sudah dibagi
train_df = pd.read_csv('train_df.csv')
test_df = pd.read_csv('test_df.csv')

# Gunakan subset kecil untuk mempercepat pelatihan
print("\n[INFO] Menggunakan 15% data untuk pelatihan cepat...")
train_df = train_df.sample(frac=0.15, random_state=42).reset_index(drop=True)
test_df = test_df.sample(frac=0.15, random_state=42).reset_index(drop=True)

print(f"\nData training: {len(train_df)} gambar")
print(f"Data testing: {len(test_df)} gambar")

# Langkah 4: Membangun Model VGG16
print("\n" + "=" * 60)
print("MEMBANGUN MODEL TRANSFER LEARNING VGG16")
print("=" * 60)

# 1. Load VGG16 sebagai base_model
base_model = VGG16(
    weights='imagenet',
    include_top=False,
    input_shape=(224, 224, 3)
)

# 2. Freeze semua layer di base_model
base_model.trainable = False

# 3. Membangun model Sequential dengan custom head
model = Sequential([
    base_model,
    Flatten(),
    Dense(512, activation='relu'),
    Dropout(0.5),
    Dense(5, activation='softmax')
])

# Tampilkan model summary
print("\nModel Summary:")
print("-" * 60)
model.summary()

# Langkah 5: Generator Data & Augmentasi
print("\n" + "=" * 60)
print("MEMBUAT GENERATOR DATA")
print("=" * 60)

# 1. Train datagen dengan augmentasi
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=20,
    horizontal_flip=True,
    zoom_range=0.2,
    width_shift_range=0.1,
    height_shift_range=0.1,
    shear_range=0.1
)

# 2. Test datagen HANYA normalisasi
test_datagen = ImageDataGenerator(rescale=1./255)

# 3. Train generator
train_generator = train_datagen.flow_from_dataframe(
    train_df,
    x_col='image_path',
    y_col='masterCategory',
    target_size=(224, 224),
    batch_size=64,
    class_mode='categorical',
    shuffle=True
)

# 4. Test generator
test_generator = test_datagen.flow_from_dataframe(
    test_df,
    x_col='image_path',
    y_col='masterCategory',
    target_size=(224, 224),
    batch_size=64,
    class_mode='categorical',
    shuffle=False
)

print("\nKelas yang ditemukan:")
print(train_generator.class_indices)

# Langkah 6: Kompilasi & Pelatihan
print("\n" + "=" * 60)
print("KOMPILASI DAN PELATIHAN MODEL")
print("=" * 60)

# Kompilasi model
model.compile(
    optimizer=Adam(learning_rate=0.0001),
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

# Melatih model
print("\nMemulai pelatihan model (5 epochs)...")
print("Waktu estimasi: 30-60 menit")
print("-" * 60)

history = model.fit(
    train_generator,
    validation_data=test_generator,
    epochs=5,  # Dikurangi dari 10 menjadi 5
    verbose=1
)

# Simpan model
model.save('fashion_classifier_model.h5')
print("\n[OK] Model tersimpan sebagai 'fashion_classifier_model.h5'")

# Langkah 7: Plot Evaluasi
print("\n" + "=" * 60)
print("MEMBUAT PLOT EVALUASI")
print("=" * 60)

# Plot Training & Validation Accuracy
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot(history.history['accuracy'], label='Training Accuracy', marker='o')
plt.plot(history.history['val_accuracy'], label='Validation Accuracy', marker='s')
plt.title('Training & Validation Accuracy')
plt.xlabel('Epoch')
plt.ylabel('Accuracy')
plt.legend()
plt.grid(True, alpha=0.3)

# Plot Training & Validation Loss
plt.subplot(1, 2, 2)
plt.plot(history.history['loss'], label='Training Loss', marker='o')
plt.plot(history.history['val_loss'], label='Validation Loss', marker='s')
plt.title('Training & Validation Loss')
plt.xlabel('Epoch')
plt.ylabel('Loss')
plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('training_history.png', dpi=300, bbox_inches='tight')
print("[OK] Plot tersimpan sebagai 'training_history.png'")
plt.close()

# Tampilkan hasil akhir
print("\n" + "=" * 60)
print("HASIL PELATIHAN")
print("=" * 60)
print(f"\nAkurasi Training Akhir: {history.history['accuracy'][-1]*100:.2f}%")
print(f"Akurasi Validation Akhir: {history.history['val_accuracy'][-1]*100:.2f}%")
print(f"\nModel tersimpan: fashion_classifier_model.h5")
print("\n[OK] Sekarang jalankan UI dengan: python app.py")
print("=" * 60)

