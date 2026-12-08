# NIM  : Farid Rahman
# Nama : 22615048
# Soal 1 - Kartu Peserta Praktikum


def buat_kartu(nama, nim, kelas):
    nama = nama.strip().title()
    kelas = kelas.strip().upper()
    kode = kelas + "-" + nim[-3:]

    print(f"{'Nama':<8}: {nama}")
    print(f"{'NIM':<8}: {nim}")
    print(f"{'Kelas':<8}: {kelas}")
    print(f"{'Kode':<8}: {kode}")


# Data uji
uji = [
    (" farid rahman ", "22615048", " sti-b "),
]

for i, (nama, nim, kelas) in enumerate(uji, start=1):
    assert len(nim) >= 3 and " " not in nim, "NIM minimal 3 karakter & tanpa spasi"
    print(f"--- Uji {'AB'[i-1]} ---")
    buat_kartu(nama, nim, kelas)
    print()

    print("=================================")
    print("   KARTU PESERTA PRAKTIKUM")
    print("=================================")