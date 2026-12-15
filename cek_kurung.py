# PEMERIKSAAN KECOCOKAN TANDA KURUNG MENGGUNAKAN TUMPUKAN
# TUGAS PRAKTIKUM STI104 - BAGIAN C3

from tumpukan import buat_tumpukan, push, pop, is_empty


def periksa_kurung(teks):
    """Memeriksa apakah tanda kurung (), [], dan {} dalam teks cocok dan seimbang."""
    tumpukan = buat_tumpukan()
    pasangan = {")": "(", "]": "[", "}": "{"}
    kurung_buka = {"(", "[", "{"}

    for karakter in teks:
        if karakter in kurung_buka:
            push(tumpukan, karakter)
        elif karakter in pasangan:
            if is_empty(tumpukan):
                return False
            puncak = pop(tumpukan)
            if puncak != pasangan[karakter]:
                return False

    return is_empty(tumpukan)
