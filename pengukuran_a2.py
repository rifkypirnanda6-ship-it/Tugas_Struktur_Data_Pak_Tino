# PENGUKURAN EMPIRIS KOMPLEKSITAS WAKTU
# TUGAS PRAKTIKUM STI104 - BAGIAN A2

import time


def potongan_1(n):
    """Potongan 1 dari A1 — kompleksitas O(n)."""
    total = 0
    for i in range(n):
        total = total + i
    for j in range(n):
        total = total + j
    return total


def potongan_2(n):
    """Potongan 2 dari A1 — kompleksitas O(n^2)."""
    total = 0
    for i in range(n):
        for j in range(n):
            total = total + 1
    return total


def potongan_3(n):
    """Potongan 3 dari A1 — kompleksitas O(n) karena loop dalam konstan 50 kali."""
    total = 0
    for i in range(n):
        for j in range(50):
            total = total + 1
    return total


def potongan_4(n):
    """Potongan 4 dari A1 — kompleksitas O(log n)."""
    langkah = 0
    i = n
    while i > 1:
        i = i // 2
        langkah = langkah + 1
    return langkah


def potongan_5(data):
    """Potongan 5 dari A1 — kompleksitas O(n^2) pada kasus terburuk (semua unik)."""
    unik = []
    for x in data:
        if x not in unik:
            unik.append(x)
    return unik


def ukur_lima_ronde(fungsi, daftar_n, jumlah_ronde=5):
    """Mengukur lima ukuran n secara berurutan lalu mengulanginya lima ronde."""
    hasil = {n: [] for n in daftar_n}
    for _ in range(jumlah_ronde):
        for n in daftar_n:
            mulai = time.perf_counter()
            fungsi(n)
            selesai = time.perf_counter()
            hasil[n].append(selesai - mulai)
    return hasil


def cetak_tabel(judul, daftar_n, hasil):
    """Menampilkan tabel ukuran n, waktu median (ms), dan rasio penggandaan."""
    print(f"\n=== {judul} ===")
    print(f"{'n':>8} | {'Median (detik)':>15} | {'Median (ms)':>12} | {'Rasio':>8}")
    print("-" * 52)
    median_sebelumnya = None
    for n in daftar_n:
        waktu_sorted = sorted(hasil[n])
        median = waktu_sorted[len(waktu_sorted) // 2]
        if median_sebelumnya is None or median_sebelumnya == 0:
            rasio_str = "-"
        else:
            rasio_str = f"{median / median_sebelumnya:.2f}x"
        print(
            f"{n:8} | {median:15.6f} | {median * 1000:12.4f} | {rasio_str:>8}"
        )
        median_sebelumnya = median


if __name__ == "__main__":
    # Pilihan 1: potongan_3 (O(n)) dengan n = 1.000 s.d. 16.000
    ukuran_linear = [1000, 2000, 4000, 8000, 16000]
    hasil_3 = ukur_lima_ronde(potongan_3, ukuran_linear)
    cetak_tabel("Potongan 3 — O(n)", ukuran_linear, hasil_3)

    # Pilihan 2: potongan_2 (O(n^2)) dengan n = 250 s.d. 4.000
    ukuran_kuadratik = [250, 500, 1000, 2000, 4000]
    hasil_2 = ukur_lima_ronde(potongan_2, ukuran_kuadratik)
    cetak_tabel("Potongan 2 — O(n^2)", ukuran_kuadratik, hasil_2)
