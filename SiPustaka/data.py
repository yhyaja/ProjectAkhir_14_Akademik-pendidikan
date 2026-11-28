# DATA: tempat semua data disimpan

# Data akun, keyID user
akun = {"0000": {"username": "admin", "password": "admin123", "role": "admin"}}
nomor = {"terakhir": 0}  # nomor ID terakhir

# 12 jenis kategori, pakai tuple karena tidak diubah
KATEGORI = (
    "Fiksi",
    "Pelajaran",
    "Sejarah",
    "Pengetahuan",
    "Seni",
    "Resep",
    "Komputer",
    "Agama",
    "Biografi",
    "Kesehatan",
    "Komik",
    "Bahasa",
)
# Huruf awal kode buku, urutannya sama dengan KATEGORI
HURUF_KODE = "ABCDEFGHIJKL"

# Data buku, 1 buku untuk tiap kategori
buku = {
    "A01": {"judul": "Petualangan di Hutan", "kategori": "Fiksi", "stok": 4},
    "B01": {"judul": "Matematika Dasar", "kategori": "Pelajaran", "stok": 5},
    "C01": {"judul": "Sejarah Indonesia", "kategori": "Sejarah", "stok": 3},
    "D01": {"judul": "Ensiklopedia Sains", "kategori": "Pengetahuan", "stok": 4},
    "E01": {"judul": "Belajar Melukis", "kategori": "Seni", "stok": 2},
    "F01": {"judul": "Resep Memasak", "kategori": "Resep", "stok": 3},
    "G01": {"judul": "Dasar Pemrograman", "kategori": "Komputer", "stok": 3},
    "H01": {"judul": "Kisah Teladan", "kategori": "Agama", "stok": 5},
    "I01": {"judul": "Biografi Habibie", "kategori": "Biografi", "stok": 2},
    "J01": {"judul": "Hidup Sehat", "kategori": "Kesehatan", "stok": 3},
    "K01": {"judul": "Komik Si Kancil", "kategori": "Komik", "stok": 4},
    "L01": {"judul": "Kamus Bahasa Inggris", "kategori": "Bahasa", "stok": 2},
}

# Karakter yang boleh diketik
HURUF_ANGKA = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
