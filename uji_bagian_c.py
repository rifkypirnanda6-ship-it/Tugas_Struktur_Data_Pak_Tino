# PENGUJIAN & BENCHMARK BAGIAN C
# TUGAS PRAKTIKUM STI104 - BAGIAN C2, C3, DAN C4

import random
import time

from pengurutan import bubble_sort, selection_sort, insertion_sort
from cek_kurung import periksa_kurung
from antrean_melingkar import buat_antrean, is_empty, is_full, enqueue, dequeue


def cek(nama_uji, hasil, harapan):
    """Menampilkan hasil dan harapan berdampingan serta menandai kegagalan."""
    print(f"{nama_uji}: {hasil} | harapan: {harapan}")
    if hasil != harapan:
        print("  GAGAL")


print("================================================================")
print("      BAGIAN C1: VERIFIKASI KEBENARAN ALGORITMA PENGURUTAN")
print("================================================================")
sampel = [64, 25, 12, 22, 11, 12]
harapan_urut = sorted(sampel)
cek("bubble_sort   ", bubble_sort(sampel.copy()), harapan_urut)
cek("selection_sort", selection_sort(sampel.copy()), harapan_urut)
cek("insertion_sort", insertion_sort(sampel.copy()), harapan_urut)

print("\n================================================================")
print("      BAGIAN C2: BENCHMARK PENGURUTAN (n = 2.000, MEDIAN 5x)")
print("================================================================")
random.seed(42)
n = 2000
jenis_data = [
    ("Acak", [random.randint(1, 100000) for _ in range(n)]),
    ("Sudah Terurut", list(range(n))),
    ("Terurut Terbalik", list(range(n, 0, -1))),
]
algoritma = [
    ("Bubble Sort (Early Stop)", bubble_sort),
    ("Selection Sort", selection_sort),
    ("Insertion Sort", insertion_sort),
]

hasil_waktu = {
    (nama_data, nama_algo): []
    for nama_data, _ in jenis_data
    for nama_algo, _ in algoritma
}

# Ukur 5 ronde berurutan dengan salinan data.copy() yang identik
for _ in range(5):
    for nama_data, data_asli in jenis_data:
        for nama_algo, fungsi_sort in algoritma:
            salinan = data_asli.copy()
            mulai = time.perf_counter()
            fungsi_sort(salinan)
            selesai = time.perf_counter()
            hasil_waktu[(nama_data, nama_algo)].append(selesai - mulai)

print(f"{'Jenis Data':<18} | {'Algoritma':<26} | {'Median (ms)':>12}")
print("-" * 62)
for nama_data, _ in jenis_data:
    for nama_algo, _ in algoritma:
        daftar_w = sorted(hasil_waktu[(nama_data, nama_algo)])
        median_ms = daftar_w[len(daftar_w) // 2] * 1000
        print(f"{nama_data:<18} | {nama_algo:<26} | {median_ms:12.4f}")

print("\n================================================================")
print("      BAGIAN C3: PENGUJIAN KECOCOKAN TANDA KURUNG")
print("================================================================")
uji_kurung = [
    ("valid bersarang '{[a + (b * c)] - d}'", "{[a + (b * c)] - d}", True),
    ("valid berurutan '()[]{}'", "()[]{}", True),
    ("kurung tutup berlebih '(a + b))'", "(a + b))", False),
    ("kurung buka tak ditutup '({[a + b]'", "({[a + b]", False),
    ("urutan silang '([)]'", "([)]", False),
    ("teks kosong ''", "", True),
]
for ket, teks, harapan in uji_kurung:
    cek(f"periksa_kurung ({ket})", periksa_kurung(teks), harapan)

print("\n================================================================")
print("      BAGIAN C4: PENGUJIAN ANTREAN MELINGKAR (KAPASITAS = 3)")
print("================================================================")
q = buat_antrean(3)
cek("is_empty awal", is_empty(q), True)
cek("is_full awal", is_full(q), False)
cek("dequeue saat kosong", dequeue(q), None)
cek("enqueue('A')", enqueue(q, "A"), True)
cek("enqueue('B')", enqueue(q, "B"), True)
cek("enqueue('C')", enqueue(q, "C"), True)
cek("is_full setelah 3 item", is_full(q), True)
cek("enqueue('D') saat penuh", enqueue(q, "D"), False)
cek("dequeue() -> A", dequeue(q), "A")
cek("dequeue() -> B", dequeue(q), "B")
cek("enqueue('D') wrap-around", enqueue(q, "D"), True)
cek("enqueue('E') wrap-around", enqueue(q, "E"), True)
cek("is_full setelah wrap-around", is_full(q), True)
cek("dequeue() -> C", dequeue(q), "C")
cek("dequeue() -> D", dequeue(q), "D")
cek("dequeue() -> E", dequeue(q), "E")
cek("is_empty akhir", is_empty(q), True)
