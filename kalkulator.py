# Kalkulator interaktif - Nur Aviva (105841101924)

JUDUL = "=== Kalkulator Praktikum Git - Nur Aviva ==="


def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def kali(a, b):
    return a * b


def bagi(a, b):
    if b == 0:
        raise ValueError("tidak bisa membagi dengan nol")
    return a / b


RIWAYAT = []

OPERASI = {
    "1": ("Tambah", "+", tambah),
    "2": ("Kurang", "-", kurang),
    "3": ("Kali", "x", kali),
    "4": ("Bagi", ":", bagi),
}


def tampilkan_menu():
    print(JUDUL)
    for kode, (nama, _, _) in OPERASI.items():
        print(f"{kode}. {nama}")
    print("9. Lihat riwayat")
    print("0. Keluar")


def baca_angka(prompt):
    while True:
        teks = input(prompt).strip().replace(",", ".")
        try:
            return float(teks)
        except ValueError:
            print("Input harus berupa angka, coba lagi.")


def hitung(kode):
    nama, simbol, fungsi = OPERASI[kode]
    a = baca_angka("Bilangan pertama: ")
    b = baca_angka("Bilangan kedua: ")
    try:
        hasil = fungsi(a, b)
    except ValueError as e:
        print(f"Error: {e}")
        return
    baris = f"{a} {simbol} {b} = {hasil}"
    RIWAYAT.append(baris)
    print(baris)


def tampilkan_riwayat():
    if not RIWAYAT:
        print("Riwayat masih kosong.")
        return
    for nomor, baris in enumerate(RIWAYAT, start=1):
        print(f"{nomor}. {baris}")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            print("Terima kasih!")
            break
        if pilihan == "9":
            tampilkan_riwayat()
        elif pilihan in OPERASI:
            hitung(pilihan)
        else:
            print("Pilihan tidak dikenal.")


if __name__ == "__main__":
    main()
