import random
import time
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

ASEAN_DATA = {
    "1": {"country": "Indonesia", "city": "Jakarta", "code": "CGK", "airline": {"name": "Garuda Indonesia", "code": "GA"}, "classes": ["First Class", "Business Class", "Economy Class"]},
    "2": {"country": "Malaysia", "city": "Kuala Lumpur", "code": "KUL", "airline": {"name": "Malaysia Airlines", "code": "MH"}, "classes": ["Business Suite", "Business Class", "Economy Class"]},
    "3": {"country": "Singapura", "city": "Singapore", "code": "SIN", "airline": {"name": "Singapore Airlines", "code": "SQ"}, "classes": ["Suites", "Business Class", "Economy Class"]},
    "4": {"country": "Thailand", "city": "Bangkok", "code": "BKK", "airline": {"name": "Thai Airways", "code": "TG"}, "classes": ["First Class", "Business Class", "Economy Class"]},
    "5": {"country": "Filipina", "city": "Manila", "code": "MNL", "airline": {"name": "Philippine Airlines", "code": "PR"}, "classes": ["Business Class", "Economy Class"]},
    "6": {"country": "Vietnam", "city": "Hanoi", "code": "HAN", "airline": {"name": "Vietnam Airlines", "code": "VN"}, "classes": ["Business Class", "Economy Class"]},
    "7": {"country": "Brunei", "city": "Bandar Seri Begawan", "code": "BWN", "airline": {"name": "Royal Brunei", "code": "BI"}, "classes": ["Business Class", "Economy Class"]},
    "8": {"country": "Laos", "city": "Vientiane", "code": "VTE", "airline": {"name": "Lao Airlines", "code": "QV"}, "classes": ["Business Class", "Economy Class"]},
    "9": {"country": "Myanmar", "city": "Yangon", "code": "RGN", "airline": {"name": "Myanmar National", "code": "UB"}, "classes": ["Business Class", "Economy Class"]},
    "10": {"country": "Kamboja", "city": "Phnom Penh", "code": "PNH", "airline": {"name": "Cambodia Angkor", "code": "K6"}, "classes": ["Business Class", "Economy Class"]},
    "11": {"country": "Timor-Leste", "city": "Dili", "code": "DIL", "airline": {"name": "Aero Dili", "code": "8G"}, "classes": ["Economy Class"]}
}

def tambah_tiket(database):
    print("\n--- BUAT BOARDING PASS (CREATE) ---")
    nama = input("Nama Penumpang : ").strip()
    if not nama:
        print(" Nama tidak boleh kosong!")
        return

    print("\nPilih Negara Tujuan (1-11):")
    for k, v in ASEAN_DATA.items():
        print(f"[{k}] {v['country']} ({v['city']}) - {v['airline']['name']}")
    
    pilih_negara = input("Pilih (1-11): ").strip()
     
    if pilih_negara not in ASEAN_DATA:
        print(" Pilihan tidak valid.")
        return
    
    dest = ASEAN_DATA[pilih_negara]
    
    print("\nPilih Kelas:")
    for i, cls in enumerate(dest['classes'], 1):
        print(f"[{i}] {cls}")
    
    try:
        pilih_cls = int(input("Pilih nomor kelas: ")) - 1
        kelas = dest['classes'][pilih_cls]
    except:
        kelas = "Economy Class"

    # Input Jadwal Keberangkatan
    print("\n--- JADWAL KEBERANGKATAN ---")
    print("Format tanggal: DD-MM-YYYY (Contoh: 25-12-2026)")
    tgl_input = input("Masukkan Tanggal Keberangkatan: ").strip()
    jam_input = input("Masukkan Jam Keberangkatan (HH:MM, contoh: 14:30): ").strip()
    
    # Validasi format sederhana
    if not tgl_input or not jam_input:
        jadwal = (datetime.datetime.now() + datetime.timedelta(days=1)).strftime("%d-%m-%Y %H:%M")
        print(f" Menggunakan jadwal default: {jadwal}")
    else:
        jadwal = f"{tgl_input} {jam_input}"

    flight = f"{dest['airline']['code']}-{random.randint(100, 999)}"
    seat = f"{random.randint(1, 30)}{random.choice(['A', 'B', 'C', 'D'])}"
    waktu_pesan = datetime.datetime.now().strftime("%d %b %Y - %H:%M")

    print("\n Mencetak Boarding Pass...")
    time.sleep(1)

    print("=" * 50)
    print(f" MASKAPAI : {dest['airline']['name'].upper()}")
    print(f" NAMA     : {nama.upper()}")
    print(f" TUJUAN   : {dest['country']} ({dest['city']})")
    print(f" FLIGHT   : {flight} | SEAT: {seat}")
    print(f" KELAS    : {kelas}")
    print(f" JADWAL   : {jadwal}")
    print(f" DIBUAT   : {waktu_pesan}")
    print("=" * 50)

    database.append({
        "nama": nama, 
        "tujuan": f"{dest['country']}", 
        "flight": flight, 
        "seat": seat, 
        "kelas": kelas,
        "jadwal": jadwal
    })
    simpan_data(database)
    print(" Tiket berhasil disimpan ke file data_tiket.txt!")

def lihat_tiket(database):
    if not database:
        print("\n Belum ada data tiket.")
        return
    print("\n--- DAFTAR TIKET (READ) ---")
    for i, t in enumerate(database, 1):
        print(f"{i}. {t['nama']} | {t['tujuan']} | Flight: {t['flight']} | Seat: {t['seat']} | Jadwal: {t.get('jadwal', '-')}")

def cari_tiket(database):
    keyword = input("\nCari nama penumpang: ").strip().lower()
    hasil = [t for t in database if keyword in t['nama'].lower()]
    if hasil:
        print("\n--- HASIL PENCARIAN ---")
        for t in hasil:
            print(f"- {t['nama']} | Tujuan: {t['tujuan']} | Flight: {t['flight']} | Jadwal: {t.get('jadwal', '-')}")
    else:
        print(" Data tidak ditemukan.")

def update_tiket(database):
    lihat_tiket(database)
    if not database: return
    try:
        idx = int(input("\nPilih nomor tiket yang mau diubah: ")) - 1
        if 0 <= idx < len(database):
            baru = input("Masukkan nama baru: ").strip()
            database[idx]['nama'] = baru
            simpan_data(database)
            print(" Data berhasil diperbarui!")
        else:
            print(" Nomor tidak valid.")
    except:
        print(" Masukkan angka.")

def hapus_tiket(database):
    lihat_tiket(database)
    if not database: return
    try:
        idx = int(input("\nPilih nomor tiket yang mau dihapus: ")) - 1
        if 0 <= idx < len(database):
            dihapus = database.pop(idx)
            simpan_data(database)
            print(f" Tiket atas nama {dihapus['nama']} berhasil dihapus!")
        else:
            print(" Nomor tidak valid.")
    except:
        print(" Masukkan angka.")

def main():
    database = muat_data()
    while True:
        print("\n=== APLIKASI BOARDING PASS ASEAN ===")
        print("[1] Buat Tiket (Create)")
        print("[2] Lihat Tiket (Read)")
        print("[3] Cari Tiket (Searching)")
        print("[4] Ubah Tiket (Update)")
        print("[5] Hapus Tiket (Delete)")
        print("[6] Keluar")
        
        pilih = input("Pilih menu (1-6): ").strip()
        if pilih == "1": tambah_tiket(database)
        elif pilih == "2": lihat_tiket(database)
        elif pilih == "3": cari_tiket(database)
        elif pilih == "4": update_tiket(database)
        elif pilih == "5": hapus_tiket(database)
        elif pilih == "6": 
            print("Terima kasih!")
            break
        else:
            print(" Pilihan salah.")

if __name__ == "__main__":
    main()