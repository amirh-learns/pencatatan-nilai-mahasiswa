from function.mahasiswa import hapus_data_mahasiswa, tambah_data_mahasiswa, tampilkan_data_mahasiswa, tampilkan_menu_mahasiswa
from models.menu import Menu

def main():
    daftar_menu: list[Menu] = [
        Menu(id="tambah_data", label="Tambah Mahasiswa", fungsi=tambah_data_mahasiswa),
        Menu(id="tampilkan_data", label="Tampilkan Data Mahasiswa", fungsi=tampilkan_data_mahasiswa),
        Menu(id="hapus_data", label="Hapus Data Mahasiswa", fungsi=hapus_data_mahasiswa)
    ]

    print("Selamat datang di menu mahasiswa.")

    while True:
        kata_kunci_untuk_keluar = "exit"
        tampilkan_menu_mahasiswa(daftar_menu, kata_kunci_untuk_keluar)
        rentang_pilihan_menu = len(daftar_menu) + 1

        pilihan_menu = input(f"\nPilih menu ({1}-{rentang_pilihan_menu}): ")

        if pilihan_menu.isdigit():
            indeks_pilihan = int(pilihan_menu) - 1

            if indeks_pilihan == len(daftar_menu):
                print("Keluar dari program.")
                break

            elif 0 <= indeks_pilihan <= len(daftar_menu):
                daftar_menu[indeks_pilihan].fungsi()
            else:
                print(f"\nMasukan tidak valid. Pilih rentang ({1}-{rentang_pilihan_menu})")
        else:
            if pilihan_menu.strip().lower() == kata_kunci_untuk_keluar:
                print("Keluar dari program.")
                break

            for menu in daftar_menu:
                if pilihan_menu.strip().lower() == menu.id:
                    menu.fungsi()
                    break

            else:
                print(f"\nMasukan tidak valid. Pilih rentang ({1}-{rentang_pilihan_menu})")

main()
