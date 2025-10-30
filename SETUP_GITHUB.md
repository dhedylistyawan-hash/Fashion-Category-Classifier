# 📤 Cara Upload Project ke GitHub

Panduan lengkap untuk mengupload proyek Fashion Classifier ke GitHub.

## 📋 Langkah 1: Siapkan Akun GitHub

1. Buka [github.com](https://github.com) dan login
2. Jika belum punya akun, buat akun gratis

## 📋 Langkah 2: Buat Repository Baru

1. Klik tombol **"+"** di pojok kanan atas
2. Pilih **"New repository"**
3. Isi informasi:
   - **Repository name:** `Fashion-Classifier` atau `fashion-classifier-cnn`
   - **Description:** "Fashion Category Classification with CNN using VGG16 Transfer Learning"
   - **Public** atau **Private** (pilih yang diinginkan)
   - **JANGAN** centang "Initialize with README"
4. Klik **"Create repository"**

## 📋 Langkah 3: Open Terminal di Project Folder

Buka terminal/PowerShell di folder proyek Anda:
```bash
cd C:\Users\pusbi\OneDrive\Desktop\FashionProject
```

## 📋 Langkah 4: Install Git (Jika Belum Ada)

Download: https://git-scm.com/download/win

## 📋 Langkah 5: Inisialisasi Git

```bash
git init
```

## 📋 Langkah 6: Tambahkan File ke Git

```bash
git add .
```

## 📋 Langkah 7: Buat Commit Pertama

```bash
git commit -m "Initial commit: Fashion Classifier with CNN and Modern UI"
```

## 📋 Langkah 8: Hubungkan dengan GitHub

Copy URL repository dari GitHub (misalnya: `https://github.com/username/Fashion-Classifier.git`)

```bash
git remote add origin https://github.com/USERNAME/REPO-NAME.git
git branch -M main
git push -u origin main
```

## 📋 Langkah 9: Login GitHub

Terminal akan meminta login GitHub:
- Username: username GitHub Anda
- Password: **Personal Access Token** (bukan password biasa!)

Jika belum punya Personal Access Token:
1. GitHub → Settings → Developer settings → Personal access tokens
2. Generate new token (classic)
3. Beri nama: "Fashion Project"
4. Check semua permission
5. Copy token
6. Paste sebagai password di terminal

## ✅ Selesai!

Repository Anda sekarang sudah ada di GitHub!

## 📝 File yang Tidak Di-Upload

File-file berikut TIDAK akan diupload (ada di `.gitignore`):
- ❌ `fashion_classifier_model.h5` (terlalu besar ~500MB)
- ❌ `images/` folder (terlalu besar)
- ❌ Training data besar lainnya
- ❌ File cache Python

File-file yang AKAN diupload:
- ✅ `app.py` - UI application
- ✅ `exploration.py` - EDA script
- ✅ `train_model.py` - Training script
- ✅ `predict.py` - Prediction function
- ✅ `requirements.txt` - Dependencies
- ✅ `README.md` - Documentation
- ✅ Semua file `.md` (dokumentasi)
- ✅ `train_df.csv` & `test_df.csv` - Dataset ringkas

## 🔄 Update Project di GitHub

Setelah melakukan perubahan:

```bash
git add .
git commit -m "Update: deskripsi perubahan"
git push
```

## 📸 Screenshot

Anda bisa menambahkan screenshot hasil UI di folder `screenshots/` di GitHub.

## 🎯 Tips

1. **Commit sering-sering** dengan pesan yang jelas
2. **Jangan commit file besar** - gunakan `.gitignore`
3. **Update README** dengan informasi terbaru
4. **Tambahkan screenshots** untuk visualisasi
5. **Gunakan branch** untuk development (opsional)

## 📚 Referensi

- [Git Documentation](https://git-scm.com/doc)
- [GitHub Docs](https://docs.github.com)
- [Create Personal Access Token](https://github.com/settings/tokens)

Selamat! Proyek Anda sekarang bisa dilihat oleh semua orang di GitHub! 🎉

