# Bagian 02 — String dan Pengolahan Teks

## Penganalisis Soal Cerita Matematika

File program: [`analisis_soal_cerita.py`](analisis_soal_cerita.py)

### Tujuan Program
Siswa sering kesulitan memahami soal cerita: angka mana yang dipakai, operasi apa yang diperlukan, dan apa yang sebenarnya ditanyakan. Program ini **menganalisis teks soal cerita matematika** dan menampilkan informasi yang bermakna:

- jumlah karakter, kata, dan kalimat;
- **angka-angka** yang muncul dalam soal (termasuk ribuan `12.500` dan desimal `2,5`);
- **kata kunci operasi** (mis. *pecah, sisa* → pengurangan; *setiap* → perkalian) dan dugaan operasi hitungnya;
- **kalimat pertanyaan** pada soal;
- teks soal yang sudah **dirapikan formatnya** (spasi berlebih dihapus) dan judul singkat huruf kapital.

### Cara Menjalankan
```bash
python analisis_soal_cerita.py
```
Ketik soal cerita lalu tekan Enter. Jika langsung menekan Enter (kosong), program memakai contoh soal bawaan.

### Pemenuhan Ketentuan Soal
| Ketentuan | Implementasi |
|---|---|
| Menerima masukan teks dari pengguna / teks di program | `input()` dari pengguna, atau `CONTOH_SOAL` bila kosong |
| Minimal 3 operasi/method string | `len()`, `lower()`, `upper()`, `title()`, `split()`, `join()`, `replace()`, `find()`, `rfind()`, `strip()`, `endswith()`, `isdigit()`, slicing `teks[:panjang]`, akses indeks `teks[i]` |
| Informasi yang bermakna | jumlah kata/kalimat, daftar angka, dugaan operasi, kalimat pertanyaan, teks yang dirapikan |

### Langkah-langkah Algoritma
1. **Mulai.** Baca teks soal dari pengguna dengan `input().strip()`. Jika kosong, pakai contoh soal.
2. **Rapikan spasi:** `" ".join(teks.split())` — `split()` memecah teks per kata sekaligus membuang spasi berlebih, `join()` menyatukannya kembali dengan satu spasi.
3. **Hitung karakter:** `len(teks)`, dan tanpa spasi `len(teks.replace(" ", ""))`.
4. **Hitung kata:** `len(teks.split())`.
5. **Pecah kalimat:** sisipkan penanda `|` setelah `?`, `!`, dan `. ` dengan `replace()`, lalu `split("|")` dan `strip()` setiap bagian.
6. **Ambil angka:** telusuri teks karakter demi karakter (`teks[i]`):
   - jika `isdigit()` → tambahkan ke penampung;
   - jika `.` atau `,` berada di antara dua digit → ikut ditambahkan;
   - selain itu → jika penampung tidak kosong, simpan sebagai satu bilangan.
   Setelah itu `.` dibuang (pemisah ribuan) dan `,` diganti `.` (desimal), lalu diubah ke angka.
7. **Cari kata kunci:** ubah teks ke huruf kecil dengan `lower()`, lalu untuk setiap kata kunci gunakan `find()`. Jika hasil ≠ −1, catat kata kunci, operasi, dan posisinya.
8. **Dugaan operasi:** kumpulkan jenis operasi dari kata kunci yang ditemukan tanpa duplikasi.
9. **Cari pertanyaan:** kalimat pertama yang `endswith("?")` atau mengandung kata `"berapa"`.
10. **Judul singkat:** potong 40 karakter pertama (slicing), mundur ke spasi terakhir dengan `rfind(" ")` agar kata tidak terpotong, lalu `upper()` dan beri `...`.
11. Tampilkan semua hasil. **Selesai.**

### Contoh Masukan 1 (contoh soal bawaan — tekan Enter kosong)
```
Bu Sari membeli 24 butir telur di pasar.   Sebanyak 6 butir telur pecah di perjalanan. Kemudian Bu Sari membeli lagi 12 butir telur. Berapa sisa telur yang dimiliki Bu Sari sekarang?
```

### Contoh Keluaran 1
```
============================================================
 HASIL ANALISIS SOAL CERITA
============================================================
Judul singkat      : BU SARI MEMBELI 24 BUTIR TELUR DI...
Jumlah karakter    : 180 (tanpa spasi: 150)
Jumlah kata        : 31
Jumlah kalimat     : 4
   1. Bu Sari membeli 24 butir telur di pasar.
   2. Sebanyak 6 butir telur pecah di perjalanan.
   3. Kemudian Bu Sari membeli lagi 12 butir telur.
   4. Berapa sisa telur yang dimiliki Bu Sari sekarang?
Angka dalam soal   : [24, 6, 12] (sebanyak 3 angka)
Kata kunci operasi :
   - 'membeli lagi' (posisi 102) -> penjumlahan
   - 'pecah' (posisi 64) -> pengurangan
   - 'sisa' (posisi 138) -> pengurangan
Dugaan operasi     : penjumlahan, pengurangan
Pertanyaan         : Berapa sisa telur yang dimiliki Bu Sari sekarang?
------------------------------------------------------------
Teks soal yang sudah dirapikan:
   Bu Sari membeli 24 butir telur di pasar. Sebanyak 6 butir telur pecah di perjalanan. Kemudian Bu Sari membeli lagi 12 butir telur. Berapa sisa telur yang dimiliki Bu Sari sekarang?
============================================================
```
Dari hasil ini siswa dapat menyusun model: **24 − 6 + 12 = 30 butir telur**. Perhatikan juga bahwa spasi berlebih setelah kalimat pertama sudah dirapikan.

### Contoh Masukan 2
```
Pak Budi memiliki 3 kotak. Setiap kotak berisi 15 apel seharga Rp12.500 per kg dan beratnya 2,5 kg. Berapa jumlah apel seluruhnya?
```

### Contoh Keluaran 2
```
============================================================
 HASIL ANALISIS SOAL CERITA
============================================================
Judul singkat      : PAK BUDI MEMILIKI 3 KOTAK. SETIAP KOTAK...
Jumlah karakter    : 130 (tanpa spasi: 109)
Jumlah kata        : 22
Jumlah kalimat     : 3
   1. Pak Budi memiliki 3 kotak.
   2. Setiap kotak berisi 15 apel seharga Rp12.500 per kg dan beratnya 2,5 kg.
   3. Berapa jumlah apel seluruhnya?
Angka dalam soal   : [3, 15, 12500, 2.5] (sebanyak 4 angka)
Kata kunci operasi :
   - 'jumlah' (posisi 107) -> penjumlahan
   - 'setiap' (posisi 27) -> perkalian
Dugaan operasi     : penjumlahan, perkalian
Pertanyaan         : Berapa jumlah apel seluruhnya?
------------------------------------------------------------
Teks soal yang sudah dirapikan:
   Pak Budi memiliki 3 kotak. Setiap kotak berisi 15 apel seharga Rp12.500 per kg dan beratnya 2,5 kg. Berapa jumlah apel seluruhnya?
============================================================
```
Contoh ini menunjukkan program mengenali `12.500` sebagai dua belas ribu lima ratus dan `2,5` sebagai bilangan desimal. Program juga menemukan angka yang **tidak relevan** (harga dan berat) — hal ini bisa didiskusikan dengan siswa: tidak semua angka dalam soal cerita harus dipakai.

### Keterbatasan
Dugaan operasi hanya berdasarkan kata kunci, sehingga bersifat **petunjuk**, bukan jawaban pasti (contoh 2: kata "jumlah" memunculkan "penjumlahan", padahal yang tepat adalah perkalian 3 × 15).
