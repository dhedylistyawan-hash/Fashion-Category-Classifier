import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split

# Langkah 1: Membaca dan Eksplorasi Data
print("=" * 60)
print("LANGKAH 1: MEMBACA DAN EKSPLORASI DATA")
print("=" * 60)

# Membaca file styles.csv (skip baris dengan error)
df = pd.read_csv('styles.csv', on_bad_lines='skip')

print(f"\nTotal jumlah data: {len(df)}")
print(f"\nKolom-kolom yang ada:")
print(df.columns.tolist())

# Hitung dan tampilkan 10 kategori paling umum
print("\n10 Kategori Paling Umum di masterCategory:")
print("-" * 60)
top_categories = df['masterCategory'].value_counts().head(10)
print(top_categories)

# Visualisasi
plt.figure(figsize=(12, 6))
top_categories.plot(kind='bar', color='skyblue')
plt.title('10 Kategori Paling Umum dalam Dataset Fashion')
plt.xlabel('Kategori')
plt.ylabel('Jumlah')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('top_10_categories.png', dpi=300, bbox_inches='tight')
print("\n[OK] Plot tersimpan sebagai 'top_10_categories.png'")
plt.close()

# Langkah 2: Filter & Membangun Path Gambar
print("\n" + "=" * 60)
print("LANGKAH 2: FILTER & MEMBANGUN PATH GAMBAR")
print("=" * 60)

# Filter kategori: Apparel, Footwear, dan Accessories (Bags & Watches berada di subCategory)
selected_categories = ['Apparel', 'Footwear', 'Accessories']
df_filtered = df[df['masterCategory'].isin(selected_categories)].copy()

# Buat kategori khusus untuk Bags dan Watches
df_filtered.loc[df_filtered['subCategory'] == 'Bags', 'masterCategory'] = 'Bags'
df_filtered.loc[df_filtered['subCategory'] == 'Watches', 'masterCategory'] = 'Watches'

# Filter lagi agar HANYA memiliki 5 kategori target
final_categories = ['Apparel', 'Footwear', 'Accessories', 'Bags', 'Watches']
df_filtered = df_filtered[df_filtered['masterCategory'].isin(final_categories)].copy()

print(f"\nJumlah data setelah filter: {len(df_filtered)}")
print(f"\nDistribusi kategori setelah filter:")
print(df_filtered['masterCategory'].value_counts())

# Buat kolom image_path
df_filtered['image_path'] = df_filtered['id'].apply(lambda x: f'images/{x}.jpg')

# Tampilkan 5 baris pertama
print("\n5 Baris Pertama Dataframe yang Sudah Difilter:")
print("-" * 60)
print(df_filtered[['id', 'masterCategory', 'image_path']].head())

# Langkah 3: Membagi Data
print("\n" + "=" * 60)
print("LANGKAH 3: MEMBAGI DATA")
print("=" * 60)

# Bagi data dengan stratify berdasarkan masterCategory
train_df, test_df = train_test_split(
    df_filtered,
    test_size=0.2,
    stratify=df_filtered['masterCategory'],
    random_state=42
)

print(f"\nJumlah data training: {len(train_df)}")
print(f"Jumlah data testing: {len(test_df)}")

print("\nDistribusi Kategori pada Data Training:")
print(train_df['masterCategory'].value_counts().sort_index())

print("\nDistribusi Kategori pada Data Testing:")
print(test_df['masterCategory'].value_counts().sort_index())

# Simpan dataframe ke CSV untuk digunakan di tahap berikutnya
train_df.to_csv('train_df.csv', index=False)
test_df.to_csv('test_df.csv', index=False)

print("\n[OK] Data training tersimpan sebagai 'train_df.csv'")
print("[OK] Data testing tersimpan sebagai 'test_df.csv'")
print("\n" + "=" * 60)
print("EKSPLORASI DATA SELESAI!")
print("=" * 60)

