import numpy as np
import cv2
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import load_img, img_to_array
from sklearn.preprocessing import LabelEncoder

print("=" * 60)
print("MEMBUAT FUNGSI PREDIKSI UNTUK PROSES BISNIS")
print("=" * 60)

# Load model yang sudah dilatih
model = load_model('fashion_classifier_model.h5')
print("[OK] Model berhasil dimuat")

# Definisikan nama-nama kelas (sesuai urutan index)
class_names = ['Apparel', 'Footwear', 'Accessories', 'Bags', 'Watches']
print(f"Kelas: {class_names}")


def predict_fashion_item(image_path, model, class_names):
    """
    Fungsi untuk memprediksi kategori fashion dari gambar
    
    Args:
        image_path: Path ke gambar yang akan diprediksi
        model: Model Keras yang sudah dilatih
        class_names: List nama-nama kelas
    
    Returns:
        predicted_class: Nama kelas prediksi
        confidence: Probabilitas prediksi dalam persen
    """
    try:
        # Memuat gambar dan mengubah ukuran menjadi (224, 224)
        img = load_img(image_path, target_size=(224, 224))
        
        # Mengubah gambar menjadi array NumPy
        img_array = img_to_array(img)
        
        # Normalisasi (dibagi 255.0)
        img_array = img_array / 255.0
        
        # Menambahkan dimensi batch
        img_array = np.expand_dims(img_array, axis=0)
        
        # Menjalankan prediksi
        predictions = model.predict(img_array, verbose=0)
        
        # Mendapatkan kelas dengan probabilitas tertinggi
        predicted_index = np.argmax(predictions[0])
        predicted_class = class_names[predicted_index]
        confidence = predictions[0][predicted_index] * 100
        
        # Mencetak hasil
        print(f"Gambar: {image_path}")
        print(f"Prediksi: {predicted_class}")
        print(f"Keyakinan: {confidence:.2f}%")
        
        # Tampilkan probabilitas semua kelas
        print("\nProbabilitas Semua Kelas:")
        for i, class_name in enumerate(class_names):
            prob = predictions[0][i] * 100
            print(f"  {class_name}: {prob:.2f}%")
        
        print("-" * 60)
        
        return predicted_class, confidence
        
    except Exception as e:
        print(f"[ERROR] {e}")
        return None, 0


# Contoh penggunaan
if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("CONTOH PREDIKSI")
    print("=" * 60)
    
    # Test dengan beberapa gambar contoh
    # Ganti dengan path gambar yang ada di dataset Anda
    import os
    
    if os.path.exists('images'):
        # Ambil 3 gambar random untuk testing
        import random
        image_files = [f for f in os.listdir('images') if f.endswith('.jpg')]
        
        if len(image_files) >= 3:
            test_images = random.sample(image_files, 3)
            
            for img_file in test_images:
                img_path = f"images/{img_file}"
                predict_fashion_item(img_path, model, class_names)
                print()
    
    print("=" * 60)
    print("FUNGSI PREDIKSI SELESAI!")
    print("=" * 60)

