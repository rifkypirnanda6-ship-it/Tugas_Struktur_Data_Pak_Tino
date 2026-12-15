# IMPLEMENTASI ADT TUMPUKAN BERBASIS LIST (MODUL 6 §C.8)
# TUGAS PRAKTIKUM STI104 - BAGIAN B1


def buat_tumpukan():
    """Membuat tumpukan kosong berbasis list. Kompleksitas waktu: O(1)."""
    return []


def push(tumpukan, item):
    """Menambahkan elemen ke puncak tumpukan. Kompleksitas waktu: O(1) diamortisasi."""
    tumpukan.append(item)


def pop(tumpukan):
    """Menghapus dan mengembalikan elemen puncak, atau None jika kosong. Kompleksitas waktu: O(1)."""
    if is_empty(tumpukan):
        return None
    return tumpukan.pop()


def peek(tumpukan):
    """Melihat elemen puncak tanpa menghapusnya, atau None jika kosong. Kompleksitas waktu: O(1)."""
    if is_empty(tumpukan):
        return None
    return tumpukan[-1]


def is_empty(tumpukan):
    """Memeriksa apakah tumpukan kosong (True/False). Kompleksitas waktu: O(1)."""
    return len(tumpukan) == 0


def size(tumpukan):
    """Mengembalikan jumlah elemen dalam tumpukan. Kompleksitas waktu: O(1)."""
    return len(tumpukan)
