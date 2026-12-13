"""
Bagian 02 - String dan Pengolahan Teks
Program Penganalisis Soal Cerita Matematika

Program menerima teks soal cerita, lalu menampilkan:
- jumlah karakter, kata, dan kalimat
- angka-angka yang muncul dalam soal
- kata kunci operasi hitung dan dugaan operasinya
- kalimat pertanyaan pada soal
- teks soal yang sudah dirapikan formatnya
"""

CONTOH_SOAL = (
    "Bu Sari membeli 24 butir telur di pasar.   Sebanyak 6 butir telur pecah "
    "di perjalanan. Kemudian Bu Sari membeli lagi 12 butir telur. "
    "Berapa sisa telur yang dimiliki Bu Sari sekarang?"
)

# Pasangan (kata kunci, operasi). Dicari pada teks huruf kecil.
KATA_KUNCI = [
    ("ditambah", "penjumlahan"),
    ("membeli lagi", "penjumlahan"),
    ("diberi", "penjumlahan"),
    ("jumlah", "penjumlahan"),
    ("total", "penjumlahan"),
    ("dikurangi", "pengurangan"),
    ("pecah", "pengurangan"),
    ("hilang", "pengurangan"),
    ("diberikan kepada", "pengurangan"),
    ("sisa", "pengurangan"),
    ("dikali", "perkalian"),
    ("setiap", "perkalian"),
    ("masing-masing", "perkalian"),
    ("dibagi", "pembagian"),
    ("sama banyak", "pembagian"),
    ("rata-rata", "pembagian"),
]


def rapikan_spasi(teks):
    """Menghapus spasi berlebih: split() lalu join() kembali."""
    return " ".join(teks.split())


def hitung_kata(teks):
    return len(teks.split())


def pecah_kalimat(teks):
    """Memecah teks menjadi kalimat berdasarkan tanda . ? !"""
    for tanda in "?!":
        teks = teks.replace(tanda, tanda + "|")
    teks = teks.replace(". ", ".|")
    kalimat = []
    for bagian in teks.split("|"):
        bagian = bagian.strip()
        if bagian != "":
            kalimat.append(bagian)
    return kalimat


def ambil_angka(teks):
    """Mengambil semua bilangan dari teks dengan menelusuri karakter satu per satu.
    Koma dianggap tanda desimal (2,5), titik di antara digit dianggap
    pemisah ribuan (12.500)."""
    hasil = []
    sementara = ""
    for i in range(len(teks)):
        c = teks[i]
        if c.isdigit():
            sementara += c
        elif c in ".," and sementara != "" and i + 1 < len(teks) and teks[i + 1].isdigit():
            sementara += c
        else:
            if sementara != "":
                hasil.append(sementara)
                sementara = ""
    if sementara != "":
        hasil.append(sementara)

    angka = []
    for s in hasil:
        s = s.replace(".", "").replace(",", ".")
        nilai = float(s)
        angka.append(int(nilai) if nilai.is_integer() else nilai)
    return angka


def cari_kata_kunci(teks):
    """Mengembalikan list (kata kunci, operasi, posisi) yang ditemukan."""
    kecil = teks.lower()
    ditemukan = []
    for kunci, operasi in KATA_KUNCI:
        posisi = kecil.find(kunci)
        if posisi != -1:
            ditemukan.append((kunci, operasi, posisi))
    return ditemukan


def cari_pertanyaan(teks):
    """Kalimat pertanyaan = kalimat berakhiran '?' atau mengandung 'berapa'."""
    for kalimat in pecah_kalimat(teks):
        if kalimat.endswith("?") or kalimat.lower().find("berapa") != -1:
            return kalimat
    return "(tidak ditemukan kalimat pertanyaan)"


def format_judul(teks, panjang=40):
    """Membuat judul singkat huruf kapital dari potongan awal soal (slicing)."""
    if len(teks) <= panjang:
        return teks.upper()
    potong = teks[:panjang]
    spasi_terakhir = potong.rfind(" ")
    if spasi_terakhir > 0:
        potong = potong[:spasi_terakhir]
    return potong.upper() + "..."


def analisis(teks):
    teks_rapi = rapikan_spasi(teks)
    kunci = cari_kata_kunci(teks_rapi)
    operasi = []
    for _, op, _ in kunci:
        if op not in operasi:
            operasi.append(op)
    return {
        "teks_rapi": teks_rapi,
        "karakter": len(teks_rapi),
        "karakter_tanpa_spasi": len(teks_rapi.replace(" ", "")),
        "kata": hitung_kata(teks_rapi),
        "kalimat": pecah_kalimat(teks_rapi),
        "angka": ambil_angka(teks_rapi),
        "kata_kunci": kunci,
        "operasi": operasi,
        "pertanyaan": cari_pertanyaan(teks_rapi),
        "judul": format_judul(teks_rapi),
    }


def tampilkan(h):
    print("\n" + "=" * 60)
    print(" HASIL ANALISIS SOAL CERITA")
    print("=" * 60)
    print(f"Judul singkat      : {h['judul']}")
    print(f"Jumlah karakter    : {h['karakter']} (tanpa spasi: {h['karakter_tanpa_spasi']})")
    print(f"Jumlah kata        : {h['kata']}")
    print(f"Jumlah kalimat     : {len(h['kalimat'])}")
    for i in range(len(h["kalimat"])):
        print(f"   {i + 1}. {h['kalimat'][i]}")
    print(f"Angka dalam soal   : {h['angka']} (sebanyak {len(h['angka'])} angka)")
    print("Kata kunci operasi :")
    if len(h["kata_kunci"]) == 0:
        print("   (tidak ada kata kunci yang dikenali)")
    for kunci, op, pos in h["kata_kunci"]:
        print(f"   - '{kunci}' (posisi {pos}) -> {op}")
    print(f"Dugaan operasi     : {', '.join(h['operasi']) if h['operasi'] else '-'}")
    print(f"Pertanyaan         : {h['pertanyaan']}")
    print("-" * 60)
    print("Teks soal yang sudah dirapikan:")
    print(f"   {h['teks_rapi']}")
    print("=" * 60)


def main():
    print("PENGANALISIS SOAL CERITA MATEMATIKA")
    print("Ketik soal cerita lalu tekan Enter.")
    print("(Kosongkan lalu tekan Enter untuk memakai contoh soal bawaan.)")
    teks = input("> ").strip()
    if teks == "":
        teks = CONTOH_SOAL
        print(f"\nMemakai contoh soal:\n{teks}")
    tampilkan(analisis(teks))


if __name__ == "__main__":
    main()
