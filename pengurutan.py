# IMPLEMENTASI ALGORITMA PENGURUTAN
# TUGAS PRAKTIKUM STI104 - BAGIAN C1


def bubble_sort(data):
    """Mengurutkan list secara menaik dengan bubble sort penghentian dini (Modul 8 §C.3)."""
    n = len(data)
    for i in range(n - 1):
        ada_tukar = False
        for j in range(n - 1 - i):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                ada_tukar = True
        if not ada_tukar:
            break
    return data


def selection_sort(data):
    """Mengurutkan list secara menaik menggunakan selection sort."""
    n = len(data)
    for i in range(n - 1):
        indeks_min = i
        for j in range(i + 1, n):
            if data[j] < data[indeks_min]:
                indeks_min = j
        if indeks_min != i:
            data[i], data[indeks_min] = data[indeks_min], data[i]
    return data


def insertion_sort(data):
    """Mengurutkan list secara menaik menggunakan insertion sort."""
    for i in range(1, len(data)):
        kunci = data[i]
        j = i - 1
        while j >= 0 and data[j] > kunci:
            data[j + 1] = data[j]
            j -= 1
        data[j + 1] = kunci
    return data
