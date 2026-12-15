# PENELUSURAN TUMPUKAN DAN PENGUJIAN PENCARIAN
# TUGAS PRAKTIKUM STI104 - BAGIAN B2 & B4

from tumpukan import buat_tumpukan, push, pop, peek, is_empty, size
from pencarian import cari_berurutan, cari_biner


def cek(nama_uji, hasil, harapan):
    """Menampilkan hasil dan harapan berdampingan serta menandai kegagalan."""
    print(f"{nama_uji}: {hasil} | harapan: {harapan}")
    if hasil != harapan:
        print("  GAGAL")


print("================================================================")
print("      BAGIAN B2: PENELUSURAN URUTAN OPERASI TUMPUKAN")
print("================================================================")
print(f"{'No':>2} | {'Operasi':<10} | {'Keluaran':>8} | {'Isi Tumpukan'}")
print("-" * 52)

s = buat_tumpukan()
langkah = [
    ("push(5)", lambda: push(s, 5)),
    ("push(8)", lambda: push(s, 8)),
    ("pop()", lambda: pop(s)),
    ("push(3)", lambda: push(s, 3)),
    ("peek()", lambda: peek(s)),
    ("push(9)", lambda: push(s, 9)),
    ("pop()", lambda: pop(s)),
    ("pop()", lambda: pop(s)),
    ("push(1)", lambda: push(s, 1)),
    ("size()", lambda: size(s)),
]

for idx, (nama_op, aksi) in enumerate(langkah, start=1):
    keluaran = aksi()
    keluaran_str = "-" if keluaran is None else str(keluaran)
    print(f"{idx:2} | {nama_op:<10} | {keluaran_str:>8} | {s}")

print("\n--- Uji Tambahan Kondisi Batas Tumpukan ---")
s_kosong = buat_tumpukan()
cek("is_empty(s_kosong)", is_empty(s_kosong), True)
cek("pop(s_kosong)", pop(s_kosong), None)
cek("peek(s_kosong)", peek(s_kosong), None)
cek("size(s_kosong)", size(s_kosong), 0)

print("\n================================================================")
print("      BAGIAN B4: PENGUJIAN PENCARIAN BERURUTAN & BINER")
print("================================================================")

kasus_uji = [
    ("target di awal", [10, 20, 30, 40, 50], 10, 0),
    ("target di tengah", [10, 20, 30, 40, 50], 30, 2),
    ("target di akhir", [10, 20, 30, 40, 50], 50, 4),
    ("target tidak ada", [10, 20, 30, 40, 50], 25, -1),
    ("satu elemen (ada)", [42], 42, 0),
    ("satu elemen (tidak ada)", [42], 7, -1),
    ("data kosong", [], 10, -1),
]

for keterangan, data, target, harapan in kasus_uji:
    cek(f"cari_berurutan ({keterangan})", cari_berurutan(data, target), harapan)
    cek(f"cari_biner     ({keterangan})", cari_biner(data, target), harapan)
