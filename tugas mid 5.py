# nama : farid rahman
# Nim  : 22615048
# kelas: B
# Soal 5 - Arsip Peserta Praktikum

NAMA_FILE = "peserta_praktikum.txt"


def arsip(peserta_awal, peserta_baru):
    teks_awal = "\n".join(peserta_awal) + "\n"

    with open(NAMA_FILE, "w", encoding="utf-8") as f:
        f.write(teks_awal)

    with open(NAMA_FILE, "a", encoding="utf-8") as f:
        f.write(peserta_baru + "\n")

    with open(NAMA_FILE, "r", encoding="utf-8") as f:
        isi = f.read()
    print(isi, end="")


# Data uji (rata kiri, di luar fungsi)
print("--- Uji A ---")
arsip(["rika", "farid", "dafan"], "tina")

print("\n--- Uji B ---")
arsip(["rifkan", "fardhan", "ririn"], "irfan")