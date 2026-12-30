import json
from json.decoder import JSONDecodeError
import os

from models.mahasiswa import Mahasiswa
from models.menu import Menu

nama_file = "mahasiswa.json"
folder = "data"

file_path = f"{folder}/{nama_file}"

def muat_data_mahasiswa() -> list[Mahasiswa]:
    if not os.path.exists(file_path):
        return []
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data_json = json.load(file)
            return [
                Mahasiswa(nama=item["nama"], nim=item["nim"], kelas=item["kelas"]) for item in data_json
            ]
    except (OSError, JSONDecodeError):
        return []

def tambah_data_mahasiswa():
    input_untuk_keluar = "exit"

    while True:
        nama_mahasiswa: str = ""
        nim_mahasiswa: str = ""
        kelas_mahasiswa: str = ""

        print("\n====== DATA MAHASISWA ======")
        print(f"Masukkan '{input_untuk_keluar}' untuk keluar.\n")

        while True:
            nama = input("Masukkan nama: ").strip()

            if not nama:
                print("Nama mahasiswa tidak boleh kosong!\n")
                return

            if nama.lower() == input_untuk_keluar:
                print("keluar dari input data mahasiswa.")
                return

            if not all(kata.isalpha() for kata in nama.split()):
                print("Nama mahasiswa hanya boleh berisi huruf!\n")
                continue

            nama_mahasiswa = nama
            break

        while True:
            nim = input("Masukkan NIM: ")

            if not nim:
                print("\nnim mahasiswa tidak boleh kosong.")
                continue

            if nim == input_untuk_keluar:
                print("\nkeluar dari input data mahasiswa.")
                return

            nim_mahasiswa = nim

            break

        while True:
            kelas = input("Masukkan Kelas: ")

            if not kelas:
                print("\nKelas mahasiswa tidak boleh kosong.")
                continue

            if kelas == input_untuk_keluar:
                print("\nkeluar dari input data mahasiswa.")
                return

            kelas_mahasiswa = kelas

            break

        mahasiswa: Mahasiswa = Mahasiswa(nama=nama_mahasiswa, nim=nim_mahasiswa, kelas=kelas_mahasiswa)

        daftar_mahasiswa: list[Mahasiswa] = muat_data_mahasiswa()
        daftar_mahasiswa.append(mahasiswa)

        json_data: list[dict] = [
            {
                "nama": mhs.nama,
                "nim": mhs.nim,
                "kelas": mhs.kelas
            } for mhs in daftar_mahasiswa
        ]

        try:
            folder = os.path.dirname(file_path)

            if folder:
                os.makedirs(folder, exist_ok=True)

            with open(file_path, "w") as file:
                json.dump(json_data, file, indent=4)
        except OSError as e:
            print(f"Gagal menyimpan data ke file: {e}\n")
        else:
            print(f"\nData {nama_mahasiswa} dengan NIM {nim_mahasiswa} dan kelas {kelas_mahasiswa} berhasil ditambahkan.")
        finally:
            print("Proses menyimpan data mahasiswa selesai.")

def hapus_data_mahasiswa():
    data: list[Mahasiswa] = muat_data_mahasiswa()

    tampilkan_data_mahasiswa()

    data_json = [
        {
            "nama": mhs.nama,
            "nim": mhs.nim,
            "kelas": mhs.kelas
        } for mhs in data
    ]

    pilihan = int(input("Masukkan NIM mahasiswa yang ingin dihapus: "))
    indeks = pilihan - 1

    data_json.pop(indeks)

    print(f"\nData mahasiswa {data[indeks].nama} dengan NIM {data[indeks].nim} berhasil dihapus.")

    try:
        with open(file_path, "w") as file:
            json.dump(data_json, file, indent=4)
    except OSError:
        print("Error")



def tampilkan_data_mahasiswa():
    data: list[Mahasiswa] = muat_data_mahasiswa()

    print("\n====== DAFTAR MAHASISWA ======")

    try:
        for i, mahasiswa in enumerate(data, start=1):
            print(f"[{i}]. Nama: {mahasiswa.nama} | NIM: {mahasiswa.nim} | Kelas: {mahasiswa.kelas}")
    except FileNotFoundError:
        print(f"File '{nama_file}' tidak ditemukan. Tambahkan dulu lewat menu nomor 1.\n")

    print("================================")

def tampilkan_menu_mahasiswa(daftar_menu: list[Menu], kata_kunci_untuk_keluar):

    print("\n====== MENU MAHASISWA ======")

    for i, menu in enumerate(daftar_menu, start=1):
        print(f"[{i}]. {menu.label} ({menu.id})")
    print(f"[{len(daftar_menu) + 1}]. Keluar ({kata_kunci_untuk_keluar})")

    print("==============================")
