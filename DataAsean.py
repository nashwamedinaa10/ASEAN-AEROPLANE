import datetime
import random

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


def buat_flight(kode_maskapai):
    return f"{kode_maskapai}-{random.randint(100, 999)}"


def buat_seat():
    return f"{random.randint(1, 30)}{random.choice(['A', 'B', 'C', 'D'])}"


def tentukan_jadwal(tgl_input, jam_input):
    tgl_input = tgl_input.strip()
    jam_input = jam_input.strip()
    if not tgl_input or not jam_input:
        jadwal = (datetime.datetime.now() + datetime.timedelta(days=1)).strftime("%d-%m-%Y %H:%M")
        return jadwal, True
    return f"{tgl_input} {jam_input}", False