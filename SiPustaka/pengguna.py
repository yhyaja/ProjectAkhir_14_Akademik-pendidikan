# PENGGUNA: daftar, profil, dan urusan akun

from bantuan import input_teks, pilih_menu
from data import akun, buku, nomor


# Mencari ID dari username
def cari_id(username):
    for id_user in akun:
        if akun[id_user]["username"].lower() == username.lower():
            return id_user
    return None


# Input username baru, dipakai saat daftar dan ganti username
def input_username(id_sendiri):
    while True:
        username = input_teks("Username: ")
        pemilik = cari_id(username)
        if username.isdigit():
            print("Username harus ada hurufnya")
        elif pemilik is not None and pemilik == id_sendiri:
            print("Username baru tidak boleh sama dengan yang lama")
        elif pemilik is not None:
            print("Username sudah dipakai, gunakan username lain")
        else:
            return username


# Daftar akun baru
def daftar():
    print("\nDaftar Akun")
    username = input_username(None)
    password = input_teks("Password: ")
    # buat ID otomatis, contoh 1 menjadi 0001
    nomor["terakhir"] += 1
    id_user = str(nomor["terakhir"]).zfill(4)
    akun[id_user] = {
        "username": username,
        "password": password,
        "role": "user",
        "pinjam": [],
        "riwayat": [],
    }
    print("\nPendaftaran berhasil, simpan data ini")
    print("Username :", username)
    print("Password :", password)


# User: melihat profil, ganti username dan password
def profil(id_user):
    user = akun[id_user]
    while True:
        menu = "\nProfil Saya\nID       : " + id_user
        menu += "\nUsername : " + user["username"]
        menu += "\nPassword : " + user["password"]
        menu += "\n1. Ganti username\n2. Ganti password\n3. Kembali"
        pilih = pilih_menu(menu, 3)
        if pilih == "1":
            user["username"] = input_username(id_user)
            print("Username sudah diganti")
        elif pilih == "2":
            user["password"] = input_teks("Password baru: ")
            print("Password sudah diganti")
        elif pilih == "3":
            break


# Admin: mengganti password user
def ganti_password_user():
    id_user = input_teks("ID user: ")
    if id_user not in akun or akun[id_user]["role"] != "user":
        print("User gak ditemukan")
        return
    akun[id_user]["password"] = input_teks("Password baru: ")
    print("Password user sudah diganti")


# Admin: menghapus akun user
def hapus_user():
    id_user = input_teks("ID user yang dihapus: ")
    if id_user not in akun or akun[id_user]["role"] != "user":
        print("User gak ditemukan")
    elif len(akun[id_user]["pinjam"]) > 0:
        print("Gak bisa dihapus, dia masih punya pinjaman")
    else:
        del akun[id_user]
        print("Akun sudah dihapus")


# Admin: melihat user, password, dan pinjamannya
def lihat_peminjaman():
    print("\nData User dan Peminjaman")
    if len(akun) == 1:
        print("Belum ada user yang daftar")
    for id_user in akun:
        if akun[id_user]["role"] == "user":
            print(
                "ID:",
                id_user,
                "| Username:",
                akun[id_user]["username"],
                "| Password:",
                akun[id_user]["password"],
            )
            if len(akun[id_user]["pinjam"]) == 0:
                print("   tidak ada pinjaman")
            for kode in akun[id_user]["pinjam"]:
                print("  ", kode, "-", buku[kode]["judul"])
