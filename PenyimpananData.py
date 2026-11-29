import datetime
import os

FILE_NAME = "data_tiket.txt"


def muat_data():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        data = []
        for line in f:
            if "|" in line:
                parts = line.strip().split("|")
                # Menyesuaikan jika data lama memiliki 5 kolom atau data baru 6 kolom (dengan jadwal)
                if len(parts) == 6:
                    nama, tujuan, flight, seat, kelas, jadwal = parts
                else:
                    nama, tujuan, flight, seat, kelas = parts
                    jadwal = datetime.datetime.now().strftime("%d-%m-%Y %H:%M")

                data.append({
                    "nama": nama,
                    "tujuan": tujuan,
                    "flight": flight,
                    "seat": seat,
                    "kelas": kelas,
                    "jadwal": jadwal
                })
        return data


def simpan_data(data):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        for t in data:
            f.write(f"{t['nama']}|{t['tujuan']}|{t['flight']}|{t['seat']}|{t['kelas']}|{t['jadwal']}\n")