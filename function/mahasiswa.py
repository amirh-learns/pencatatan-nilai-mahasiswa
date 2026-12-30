from models.menu import Menu


def tambah_mahasiswa(daftar_mahasiswa: list[str]):
    input_untuk_keluar = 0

    while True:
        print(f"Masukkan nama mahasiswa baru (Masukkan '{input_untuk_keluar}' untuk keluar).")
        mahasiswa_baru = input("> ")

        if not mahasiswa_baru:
            print("Data mahasiswa baru tidak boleh kosong.")
            return

        if mahasiswa_baru.isdigit():
            if int(mahasiswa_baru) == input_untuk_keluar:
                print("Keluar dari input mahasiswa.\n")
                break
        else:
            daftar_mahasiswa.append(mahasiswa_baru)
            print(f"Mahasiswa baru ({mahasiswa_baru}) berhasil ditambahkan.\n")

def tampilkan_menu_mahasiswa(daftar_menu: list[Menu]):

    print("====== MENU ======")

    for i, menu in enumerate(daftar_menu, start=1):
        print(f"[{i}]. {menu.label} ({menu.id})")
    print(f"[{len(daftar_menu) + 1}]. Keluar (exit)")

    print("==================")


def tampilkan_data_mahasiswa(daftar_mahasiswa: list[str]):
    if not daftar_mahasiswa:
        print("\nDaftar Mahasiswa masih kosong!\n")
        return

    print("\n====== DAFTAR MAHASISWA ======")
    for i, mahasiswa in enumerate(daftar_mahasiswa, start=1):
        print(f"[{i}]. {mahasiswa}")
    print("==============================\n")
