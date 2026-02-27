import time
import random

# helper untuk cetak dengan jeda dramatis

def dramatic_print(text):
    print(text)
    time.sleep(0.5)

# ASCII art untuk hasil permainan

def show_victory():
    print(r"""
      /\
     /  \   _ __   ___ _ __
    / /\ \ | '_ \ / _ \ '_ \
   / ____ \| |_) |  __/ | | |
  /_/    \_\ .__/ \___|_| |_|
           | |               
           |_|               
""")


def show_defeat():
    print(r"""
      _____
     / ____|
    | (___   ___ _ ____   _____ _ __
     \___ \ / _ \ '__\ \ / / _ \ '__|
     ____) |  __/ |   \ V /  __/ |
    |_____/ \___|_|    \_/ \___|_|

      __
     / _|
    | |_ ___  _ __ ___
    |  _/ _ \| '__/ _ \
    | || (_) | | |  __/
    |_| \___/|_|  \___|
""")


def game_utama():
    dramatic_print("--- MEMULAI PETUALANGAN DIGITAL ---")
    nama = input("Siapa namamu? ")
    nyawa = 100
    dramatic_print(f"Selamat datang, {nama}! Nyawamu saat ini: {nyawa}")
    dramatic_print("Pilih jalur petualanganmu:")
    dramatic_print("1. Lembah Coding")
    dramatic_print("2. Gunung Bug")
    pilihan = input("Masukkan 1 atau 2: ")

    # elemen keberuntungan
    luck = random.randint(1, 100)
    dramatic_print(f"Angka keberuntunganmu: {luck}")

    # Cabang cerita berdasarkan pilihan pengguna
    if pilihan == "1":
        dramatic_print("Kau memasuki Lembah Coding yang indah, di mana baris kode mengalir seperti sungai.")
        if luck < 30:
            dramatic_print("Namun, awan bug tiba-tiba menutupi langit. Hati-hati!")
            nyawa -= 10
        # Lanjutkan cerita Lembah Coding di sini
    elif pilihan == "2":
        dramatic_print("Kau menaiki Gunung Bug yang curam, penuh dengan tantangan dan error misterius.")
        if luck > 70:
            dramatic_print("Keberuntungan berada di sisimu, kamu menemukan jalan rahasia yang memudahkan pendakian.")
            nyawa += 10
        # Lanjutkan cerita Gunung Bug di sini
    else:
        nyawa -= 20
        dramatic_print(f"Pilihan tidak dikenal. Nyawamu berkurang 20 menjadi {nyawa}. Petualangan berakhir sebelum dimulai.")

    # hasil akhir berdasarkan nyawa
    if nyawa > 0:
        dramatic_print("Kau bertahan dalam petualangan!")
        show_victory()
    else:
        dramatic_print("Nyawamu habis. Kalah dalam pertempuran.")
        show_defeat()

    return nama, nyawa
    
if __name__ == "__main__":
    player_name = None
    while True:
        player_name, result = game_utama()
        again = input(f"Main lagi, {player_name}? ").strip().lower()
        if again != "y":
            dramatic_print("Terima kasih sudah bermain!")
            break
