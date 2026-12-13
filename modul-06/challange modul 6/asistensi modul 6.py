data_absensi = [("Andi", "Hadir"), ("Citra", "Hadir"), ("Fajar", "Hadir"), ("Budi", "Izin"), ("Eko", "Izin"), ("Dina", "Alpa"), ("Gina", "Alpa")]
hadir = []
izin = []
alpa = []

for n1, s in data_absensi:
    if s == "Hadir":
        hadir.append(n1)
    elif s == "Izin":
        izin.append(n1)
    else :
        alpa.append(n1)

print("=== HASIL ABSENSI MAHASISWA ===")
print("Daftar Hadir:", hadir)
print("Daftar Izin:", izin)
print("daftar Alpa:", alpa)