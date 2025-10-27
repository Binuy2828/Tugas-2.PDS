import pandas as pd

# === Baca data dari file CSV ===
data = pd.read_csv("calon_tni.csv")

print("=== Data Calon TNI ===")
print(data.to_string(index=False))

# === Statistik dasar tinggi badan ===
stats = data["tinggi"].describe()
print("\n=== Statistik Dasar Tinggi Badan ===")
print(stats)

rata_rata = round(stats["mean"], 2)
tertinggi = int(stats["max"])
terendah = int(stats["min"])
median = int(data["tinggi"].median())

print(f"\nRata-rata tinggi : {rata_rata} cm")
print(f"Tertinggi        : {tertinggi} cm")
print(f"Terendah         : {terendah} cm")
print(f"Median           : {median} cm")

# === Data calon di atas rata-rata ===
diatas_rata = data[data["tinggi"] > rata_rata]
print("\n=== Calon di atas rata-rata tinggi ===")
print(diatas_rata.to_string(index=False))

# === Urutan dari tertinggi ke terendah ===
urut = data.sort_values(by="tinggi", ascending=False)
print("\n=== Urutan dari Tertinggi ke Terendah ===")
print(urut.to_string(index=False))

# === Tambah kategori tinggi badan ===
def kategori_tinggi(x):
    if x >= 180:
        return "Tinggi"
    elif x >= 170:
        return "Sedang"
    else:
        return "Pendek"

data["kategori"] = data["tinggi"].apply(kategori_tinggi)

print("\n=== Data dengan Kategori ===")
print(data.to_string(index=False))

# === Jumlah calon per kategori ===
jumlah_kategori = data["kategori"].value_counts()
print("\n=== Jumlah Calon per Kategori ===")
print(jumlah_kategori)

# === Statistik lanjutan ===
std_dev = round(data["tinggi"].std(), 2)
varian = round(data["tinggi"].var(), 2)

print("\n=== Statistik Lanjutan ===")
print(f"Standar Deviasi : {std_dev}")
print(f"Variansi        : {varian}")

# === Calon dengan tinggi tertinggi ===
tertinggi_data = data.loc[data["tinggi"].idxmax()]

print("\n=== Calon dengan Tinggi Badan Tertinggi ===")
print(f"Nama   : {tertinggi_data['nama']}")
print(f"Alamat : {tertinggi_data['alamat']}")
print(f"Tinggi : {tertinggi_data['tinggi']} cm")
