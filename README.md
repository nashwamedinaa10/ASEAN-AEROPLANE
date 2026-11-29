# ASEAN AEROPLANE

ASEAN AEROPLANE ini program CLI buatan Python buat ngelola data tiket dan mencetak boarding pass penerbangan antarnegara di kawasan ASEAN. Dibuat untuk Tugas Project Akhir Praktikum Dasar Pemrograman, dan datanya disimpan otomatis ke file teks.

Program jalan di terminal, tanpa GUI, tanpa database, dan tanpa library tambahan (cuma pakai bawaan Python).

---

## Fitur

- CRUD: tambah, lihat, ubah nama penumpang, dan hapus data tiket.
- Cetak boarding pass otomatis: menghasilkan nomor penerbangan (`flight`) berdasarkan kode maskapai, nomor kursi (`seat`) acak (baris 1-30 dan kursi A-D), serta waktu pembuatan tiket.
- Dukungan 11 negara ASEAN lengkap dengan kota tujuan, kode bandara, maskapai, dan kelas penerbangan:

| No | Negara | Kota / Bandara | Maskapai |
| --- | --- | --- | --- |
| 1 | Indonesia | Jakarta (CGK) | Garuda Indonesia (GA) |
| 2 | Malaysia | Kuala Lumpur (KUL) | Malaysia Airlines (MH) |
| 3 | Singapura | Singapore (SIN) | Singapore Airlines (SQ) |
| 4 | Thailand | Bangkok (BKK) | Thai Airways (TG) |
| 5 | Filipina | Manila (MNL) | Philippine Airlines (PR) |
| 6 | Vietnam | Hanoi (HAN) | Vietnam Airlines (VN) |
| 7 | Brunei | Bandar Seri Begawan (BWN) | Royal Brunei (BI) |
| 8 | Laos | Vientiane (VTE) | Lao Airlines (QV) |
| 9 | Myanmar | Yangon (RGN) | Myanmar National (UB) |
| 10 | Kamboja | Phnom Penh (PNH) | Cambodia Angkor (K6) |
| 11 | Timor-Leste | Dili (DIL) | Aero Dili (8G) |

- Pengaturan jadwal keberangkatan: input tanggal (`DD-MM-YYYY`) dan jam (`HH:MM`). Kalau dikosongkan, otomatis pakai jadwal bawaan (`H+1` dari waktu saat ini).
- Cari tiket: pencarian berdasarkan nama penumpang (atau sebagian nama), tidak peduli huruf besar/kecil.
- Data disimpan ke file `data_tiket.txt`, jadi tidak hilang waktu program ditutup, dan tetap kompatibel kalau ada data lama berformat 5 kolom maupun format baru 6 kolom (dengan jadwal).

---

## Konsep yang dipakai

- Tipe data koleksi: `dictionary` untuk pemetaan data 11 negara ASEAN (`ASEAN_DATA`), dan `list of dictionary` untuk data tiket di memori.
- Fungsi modular: pemisahan alur ke fungsi `muat_data()`, `simpan_data()`, `tambah_tiket()`, `lihat_tiket()`, `cari_tiket()`, `update_tiket()`, `hapus_tiket()`, dan `main()`.
- Pengolahan string dan waktu: f-string, `.strip()`, `.split()`, `.lower()`, `.upper()`, serta modul `datetime` untuk format tanggal dan waktu.
- Penanganan input dan error: validasi pilihan negara/kelas/nomor tiket serta blok `try` dan `except`.
- Penyimpanan data ke file teks menggunakan pemisah `|` dengan encoding `utf-8`.

---

## Struktur file

```text
main.py                  program utama, menu CLI dan alur operasi CRUD tiket
data_tiket.txt           tempat data tiket disimpan (dibuat otomatis)
README.md                dokumentasi ini
```

---

## Anggota kelompok dan jobdesk

| Nama & NIM | Jobdesk / Tugas | Persentase pengerjaan |
| --- | --- | --- |
| Nashwa Medina Putri (J0404261148) | Perancangan alur program utama (`main`), fitur Create & Read, format cetak boarding pass, serta penyusunan `README.md` | 34% |
| Farros Al Faruq Abadi (J0404261158) | Pengelolaan data 11 negara ASEAN (`ASEAN_DATA`), fitur Search & Update tiket, serta pengaturan jadwal keberangkatan (`datetime`) | 33% |
| Dimas Firansyah (J0404261163) | Penyimpanan & pembacaan file (`muat_data` & `simpan_data` ke `data_tiket.txt`), fitur Delete tiket, validasi input, dan pengujian program | 33% |

---

## Cara menjalankan

1. Pastikan Python 3 sudah terinstal.
2. Buka terminal atau Command Prompt, lalu masuk ke folder project ini.
3. Jalankan:

```bash
python main.py
```

4. Pilih menu 1-6 sesuai kebutuhan. File `data_tiket.txt` akan dibuat otomatis di folder yang sama saat tiket disimpan.

---

## Menu utama

1. Buat Tiket (Create)
2. Lihat Tiket (Read)
3. Cari Tiket (Searching)
4. Ubah Tiket (Update)
5. Hapus Tiket (Delete)
6. Keluar