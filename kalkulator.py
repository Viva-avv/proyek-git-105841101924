# Kalkulator interaktif - Nur Aviva (105841101924)

JUDUL = "=== Kalkulator Interaktif ==="


def tampilkan_menu():
    print(JUDUL)
    print("0. Keluar")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            print("Terima kasih!")
            break
        print("Pilihan tidak dikenal.")


if __name__ == "__main__":
    main()
