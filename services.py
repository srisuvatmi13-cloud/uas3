from constants import PARKIR_KOSONG, PILIHAN_TIDAK_VALID

parkir = []

def kendaraan_masuk(plat, merek):
    parkir.append({
        "plat": plat,
        "merek": merek
    })
    return f"Motor {merek} dengan plat {plat} berhasil masuk."

def kendaraan_keluar_by_nomor(nomor):
    if not parkir:
        return PARKIR_KOSONG

    if nomor < 1 or nomor > len(parkir):
        return PILIHAN_TIDAK_VALID

    motor = parkir.pop(nomor - 1)
    return f"Motor {motor['merek']} dengan plat {motor['plat']} keluar parkiran."

def lihat_parkir():
    return parkir

