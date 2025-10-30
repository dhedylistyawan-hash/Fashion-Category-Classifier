"""
Aplikasi UI Modern untuk Klasifikasi Kategori Fashion
Menggunakan Gradio untuk interface yang user-friendly
"""
import gradio as gr
import numpy as np
from PIL import Image
import os

# Import fungsi prediksi (akan digunakan jika model sudah dilatih)
try:
    from tensorflow.keras.models import load_model
    from tensorflow.keras.preprocessing.image import load_img, img_to_array
    
    # Nama kelas
    class_names = ['Apparel', 'Footwear', 'Accessories', 'Bags', 'Watches']
    
    # Load model jika ada
    model_path = 'fashion_classifier_model.h5'
    if os.path.exists(model_path):
        model = load_model(model_path)
        model_available = True
    else:
        model = None
        model_available = False
except Exception as e:
    print(f"Note: Model belum tersedia - {e}")
    model = None
    model_available = False
    class_names = ['Apparel', 'Footwear', 'Accessories', 'Bags', 'Watches']


def predict_image(image):
    """
    Fungsi untuk memprediksi kategori fashion dari gambar
    """
    if image is None:
        return {
            "📸 Kategori Fashion": "Tidak Ada Gambar",
            "📊 Confidence": "0%"
        }, "Silakan upload gambar terlebih dahulu"
    
    # Jika model belum dilatih, tampilkan pesan demo
    if not model_available:
        # Simulasi prediksi untuk demo
        return demo_prediction(image)
    
    try:
        # Preprocess gambar
        img = image.resize((224, 224))
        img_array = np.array(img) / 255.0
        img_array = np.expand_dims(img_array, axis=0)
        
        # Prediksi
        predictions = model.predict(img_array, verbose=0)
        
        # Get predictions untuk semua kelas
        results = {}
        max_prob = 0
        predicted_class = None
        
        for i, class_name in enumerate(class_names):
            prob = predictions[0][i] * 100
            results[f"📦 {class_name}"] = f"{prob:.2f}%"
            if prob > max_prob:
                max_prob = prob
                predicted_class = class_name
        
        # Format hasil utama
        main_result = {
            "📸 Kategori Fashion": predicted_class,
            "📊 Confidence": f"{max_prob:.2f}%"
        }
        
        # Tampilkan probabilitas semua kelas
        details = "\n".join([f"{k}: {v}" for k, v in results.items()])
        
        return main_result, details
        
    except Exception as e:
        return {
            "📸 Kategori Fashion": "Error",
            "📊 Confidence": "0%"
        }, f"Error: {str(e)}"


def demo_prediction(image):
    """
    Fungsi demo untuk menampilkan contoh prediksi jika model belum dilatih
    """
    # Simulasi prediksi random untuk demo
    np.random.seed(hash(image.tobytes()) % 1000)
    probs = np.random.dirichlet(np.ones(5), size=1)[0]
    
    results = {}
    for i, class_name in enumerate(class_names):
        prob = probs[i] * 100
        results[f"📦 {class_name}"] = f"{prob:.2f}%"
    
    # Pilih kelas dengan probabilitas tertinggi
    predicted_class = class_names[np.argmax(probs)]
    confidence = np.max(probs) * 100
    
    main_result = {
        "📸 Kategori Fashion": predicted_class,
        "📊 Confidence": f"{confidence:.2f}%"
    }
    
    details = "\n".join([f"{k}: {v}" for k, v in results.items()])
    details += "\n\n⚠️ CATATAN: Ini adalah DEMO mode. Model belum dilatih. Jalankan pelatihan untuk hasil yang akurat."
    
    return main_result, details


def create_ui():
    """
    Membuat interface Gradio yang modern
    """
    with gr.Blocks(
        theme=gr.themes.Soft(),
        title="Fashion Category Classifier",
        css="""
        .gradio-container {
            max-width: 900px;
            margin: auto;
        }
        .main-header {
            text-align: center;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-radius: 10px;
            margin-bottom: 20px;
        }
        .info-box {
            background: #f0f4ff;
            padding: 15px;
            border-radius: 8px;
            border-left: 4px solid #667eea;
            margin: 20px 0;
        }
        """
    ) as ui:
        
        # Header
        gr.HTML("""
        <div class="main-header">
            <h1>👕 Fashion Category Classifier</h1>
            <p>Klasifikasi Otomatis Kategori Produk Fashion dengan AI</p>
        </div>
        """)
        
        # Info Box
        gr.HTML("""
        <div class="info-box">
            <h3>ℹ️ Cara Penggunaan:</h3>
            <ol>
                <li>Upload gambar produk fashion Anda</li>
                <li>Tunggu hasil prediksi kategori</li>
                <li>Lihat probabilitas untuk setiap kategori</li>
            </ol>
            <p><strong>Kategori yang dapat diklasifikasi:</strong> Apparel, Footwear, Accessories, Bags, Watches</p>
        </div>
        """)
        
        with gr.Row():
            with gr.Column(scale=1):
                # Upload gambar
                image_input = gr.Image(
                    type="pil",
                    label="Upload Gambar Produk",
                    height=400
                )
                
                # Tombol prediksi
                predict_btn = gr.Button(
                    "🔍 Prediksi Kategori",
                    variant="primary",
                    size="lg"
                )
                
                # Status model
                status = gr.Textbox(
                    label="Status Model",
                    value="⚠️ MODEL BELUM DILATIH - Jalankan pelatihan terlebih dahulu" if not model_available else "✅ MODEL SIAP DIGUNAKAN",
                    interactive=False
                )
            
            with gr.Column(scale=1):
                # Hasil prediksi utama
                main_output = gr.JSON(
                    label="Hasil Prediksi",
                    value={
                        "📸 Kategori Fashion": "Belum ada prediksi",
                        "📊 Confidence": "0%"
                    }
                )
                
                # Detail probabilitas
                detail_output = gr.Textbox(
                    label="Probabilitas Semua Kategori",
                    lines=8,
                    value="Silakan upload gambar untuk melihat hasil prediksi"
                )
        
        # Contoh gambar dari dataset
        with gr.Accordion("📁 Contoh Gambar dari Dataset", open=False):
            gr.HTML("""
            <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px;">
                <div style="text-align: center;">
                    <strong>Apparel</strong><br>
                    <small>Pakaian: Baju, Celana, Jacket, dll</small>
                </div>
                <div style="text-align: center;">
                    <strong>Footwear</strong><br>
                    <small>Sepatu, Sandal, Boots</small>
                </div>
                <div style="text-align: center;">
                    <strong>Accessories</strong><br>
                    <small>Topi, Kacamata, dll</small>
                </div>
                <div style="text-align: center;">
                    <strong>Bags</strong><br>
                    <small>Tas, Handbag, Backpack</small>
                </div>
                <div style="text-align: center;">
                    <strong>Watches</strong><br>
                    <small>Jam Tangan</small>
                </div>
            </div>
            """)
        
        # Footer dengan informasi
        gr.HTML("""
        <div style="text-align: center; padding: 20px; background: #f5f5f5; border-radius: 8px; margin-top: 20px;">
            <p><strong>🤖 Model AI:</strong> VGG16 Transfer Learning</p>
            <p><strong>📊 Dataset:</strong> Fashion Product Images (41,890 gambar)</p>
            <p><small>Dibuat dengan ❤️ menggunakan Gradio & TensorFlow</small></p>
        </div>
        """)
        
        # Event handler untuk tombol prediksi
        predict_btn.click(
            fn=predict_image,
            inputs=image_input,
            outputs=[main_output, detail_output]
        )
        
        # Auto-prediksi saat gambar diupload
        image_input.upload(
            fn=predict_image,
            inputs=image_input,
            outputs=[main_output, detail_output]
        )
    
    return ui


if __name__ == "__main__":
    print("=" * 60)
    print("MEMULAI APLIKASI UI FASHION CLASSIFIER")
    print("=" * 60)
    
    if not model_available:
        print("\n⚠️ PERINGATAN: Model belum dilatih!")
        print("   Aplikasi akan berjalan dalam mode DEMO")
        print("   Untuk hasil yang akurat, jalankan pelatihan terlebih dahulu:")
        print("   python train_model.py")
    
    print("\n🚀 Aplikasi akan dibuka di browser...")
    print("📍 URL: http://127.0.0.1:7860")
    print("\nTekan Ctrl+C untuk menghentikan aplikasi")
    print("=" * 60)
    
    # Jalankan aplikasi
    ui = create_ui()
    ui.launch(
        server_name="127.0.0.1",
        server_port=7860,
        share=False,
        show_error=True
    )

