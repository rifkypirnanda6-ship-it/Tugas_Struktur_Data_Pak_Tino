# IMPLEMENTASI ALGORITMA PENCARIAN BERURUTAN DAN PENCARIAN BINER
# TUGAS PRAKTIKUM STI104 - BAGIAN B3


def cari_berurutan(data, target):
    """Mencari target secara berurutan; mengembalikan indeks atau -1 jika tidak ada. Kompleksitas: O(n)."""
    for indeks in range(len(data)):
        if data[indeks] == target:
            return indeks
    return -1


def cari_biner(data, target):
    """Mencari target pada list terurut dengan pencarian biner; mengembalikan indeks atau -1. Kompleksitas: O(log n)."""
    kiri = 0
    kanan = len(data) - 1
    while kiri <= kanan:
        tengah = (kiri + kanan) // 2
        if data[tengah] == target:
            return tengah
        elif data[tengah] < target:
            kiri = tengah + 1
        else:
            kanan = tengah - 1
    return -1
