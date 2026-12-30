from function.mahasiswa import tambah_mahasiswa, tampilkan_data_mahasiswa, tampilkan_menu_mahasiswa
from models.menu import Menu

def main():
    daftar_mahasiswa: list[str] = []

    daftar_menu: list[Menu] = [
        Menu(id="tambah_mahasiswa", label="Tambah Mahasiswa", fungsi=lambda: tambah_mahasiswa(daftar_mahasiswa)),
        Menu(id="tampilkan_data_mahasiswa", label="Tampilkan Data Mahasiswa", fungsi=lambda: tampilkan_data_mahasiswa(daftar_mahasiswa))
    ]

    print("Selamat datang di menu mahasisaw.\n")

    while True:
        tampilkan_menu_mahasiswa(daftar_menu)
        rentang_pilihan_menu = len(daftar_menu) + 1

        pilihan_menu = input(f"\nPilih menu ({1}-{rentang_pilihan_menu}): ")

        if pilihan_menu.isdigit():
            indeks_pilihan = int(pilihan_menu) - 1

            if indeks_pilihan == len(daftar_menu):
                print("Keluar dari program.")
                break

            if 0 <= indeks_pilihan <= len(daftar_menu):
                daftar_menu[indeks_pilihan].fungsi()
        else:
            print(f"\nMasukkan tidak valid. Pilih rentang ({1}-{rentang_pilihan_menu})\n")

main()
