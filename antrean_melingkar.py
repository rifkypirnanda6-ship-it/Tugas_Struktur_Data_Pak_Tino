# IMPLEMENTASI ANTREAN MELINGKAR BERKAPASITAS TETAP (MODUL 6 §C.8)
# TUGAS PRAKTIKUM STI104 - BAGIAN C4


def buat_antrean(kapasitas):
    """Membuat antrean melingkar kosong berkapasitas tetap."""
    if kapasitas <= 0:
        raise ValueError("Kapasitas antrean harus lebih dari 0.")
    return {
        "data": [None] * kapasitas,
        "kapasitas": kapasitas,
        "depan": 0,
        "belakang": 0,
        "jumlah": 0,
    }


def is_empty(antrean):
    """Memeriksa apakah antrean melingkar kosong. Kompleksitas: O(1)."""
    return antrean["jumlah"] == 0


def is_full(antrean):
    """Memeriksa apakah antrean melingkar sudah penuh. Kompleksitas: O(1)."""
    return antrean["jumlah"] == antrean["kapasitas"]


def enqueue(antrean, item):
    """Menambahkan elemen ke belakang antrean; mengembalikan False jika penuh. Kompleksitas: O(1)."""
    if is_full(antrean):
        return False
    antrean["data"][antrean["belakang"]] = item
    antrean["belakang"] = (antrean["belakang"] + 1) % antrean["kapasitas"]
    antrean["jumlah"] += 1
    return True


def dequeue(antrean):
    """Mengambil elemen dari depan antrean; mengembalikan None jika kosong. Kompleksitas: O(1)."""
    if is_empty(antrean):
        return None
    item = antrean["data"][antrean["depan"]]
    antrean["data"][antrean["depan"]] = None
    antrean["depan"] = (antrean["depan"] + 1) % antrean["kapasitas"]
    antrean["jumlah"] -= 1
    return item
