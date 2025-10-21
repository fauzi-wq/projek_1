
print("PROGRAM HITUNG GAJI\n")

# Input
gaji_pokok = float(input("Gaji Pokok: "))
jam_kerja = float(input("Jam Kerja: "))

# Hitung
tunjangan = gaji_pokok * 0.20
lembur = jam_kerja
total = gaji_pokok + tunjangan + lembur
pajak = total * 0.10
gaji_bersih = total - pajak

# Bonus jika jam kerja lebih dari 200
if jam_kerja > 200:
    gaji_bersih = gaji_bersih + 20000

# Tampilkan hasil
print("\nHASIL:")
print("Gaji Pokok:", gaji_pokok)
print("Tunjangan:", tunjangan)
print("Lembur:", lembur)
print("Pajak:", pajak)
print("Gaji Bersih:", gaji_bersih)