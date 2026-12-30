from models.mahasiswa import Mahasiswa
from models.menu import Menu

nama_file = "nilai_mahasiswa.txt"

def tambah_nilai_mahasiswa(daftar_mahasiswa: list[Mahasiswa]):
    input_untuk_keluar = "exit"

    while True:
        nama_mahasiswa: str = ""
        nilai_mahasiswa: float = 0

        print("\n====== DATA MAHASISWA ======")
        print(f"Masukkan '{input_untuk_keluar}' untuk keluar.\n")

        while True:
            nama = input("Masukkan nama: ")

            if nama == input_untuk_keluar:
                print("keluar dari input data mahasiswa.")
                return
            if nama:
                nama_mahasiswa = nama
                break

            print("Nama mahasiswa tidak boleh kosong!\n")

        while True:
            nilai = input("Masukkan nilai: ")

            if not nilai:
                print("\nNilai mahasiswa tidak boleh kosong.")
                continue

            if nilai == input_untuk_keluar:
                print("\nkeluar dari input data mahasiswa.")
                return

            try:
                nilai_mahasiswa = float(nilai)
            except ValueError:
                print("\nNilai harus berupa angka.")
                continue

            if nilai_mahasiswa < 0 or nilai_mahasiswa > 100:
                print("\nNilai mahasiswa harus berada di rentang 0-100!\n")
                continue

            break


        try:
            with open(nama_file, "a") as file:
                file.writelines(f"Nama: {nama_mahasiswa} | Nilai: {nilai_mahasiswa}\n")
        except ValueError:
            print("Nilai tidak valid!.\n")
        except FileNotFoundError:
            print(f"File '{nama_file}' tidak ditemukan. Tambahkan dulu lewat menu nomor 1.\n")
        else:
            daftar_mahasiswa.append(Mahasiswa(nama=nama_mahasiswa, nilai=float(nilai_mahasiswa)))
            print(f"\nData {nama_mahasiswa} dengan nilai {nilai_mahasiswa} berhasil ditambahkan.")
        finally:
            print("Proses menyimpan data nilai mahasiswa selesai.")

def tampilkan_data_mahasiswa():

    print("\n====== DAFTAR MAHASISWA ======\n")

    try:
        with open(nama_file, "r") as file:
            print(file.read())
    except FileNotFoundError:
        print(f"File '{nama_file}' tidak ditemukan. Tambahkan dulu lewat menu nomor 1.\n")

    print("================================")

def tampilkan_menu_mahasiswa(daftar_menu: list[Menu], kata_kunci_untuk_keluar):

    print("\n====== MENU MAHASISWA ======")

    for i, menu in enumerate(daftar_menu, start=1):
        print(f"[{i}]. {menu.label} ({menu.id})")
    print(f"[{len(daftar_menu) + 1}]. Keluar ({kata_kunci_untuk_keluar})")

    print("==============================")
