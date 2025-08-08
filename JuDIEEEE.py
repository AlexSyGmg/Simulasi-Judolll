import os
import time
import random
from colorama import Fore, Style, init

init(autoreset=True)

akun_db = {}
saldo_user = {}
pinjaman_user = {}
member_user = {}
jackpot_counter = {}

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def login():
    clear()
    print(Fore.YELLOW + "==== SLOT JAHANAM AKUN MODE ====")
    print("1. Login")
    print("2. Daftar")
    pilihan = input("Pilih: ")

    if pilihan == '1':
        clear()
        print(Fore.CYAN + "Login")
        username = input("Username: ")
        password = input("Password: ")
        if username in akun_db and akun_db[username] == password:
            print(Fore.GREEN + f"Login sukses. Selamat datang, {username}!")
            for i in range(3):
                print("Loading.", end='\r')
                time.sleep(0.3)
                print("Loading..", end='\r')
                time.sleep(0.3)
                print("Loading...", end='\r')
                time.sleep(0.3)
            time.sleep(0.5)
            clear()
            main(username)
        else:
            print(Fore.RED + "Username atau password salah!")
            time.sleep(2)
            login()

    elif pilihan == '2':
        clear()
        print(Fore.CYAN + "Daftar")
        username = input("Buat username: ")
        password = input("Buat password: ")
        akun_db[username] = password
        saldo_user[username] = 0
        pinjaman_user[username] = 0
        member_user[username] = False
        jackpot_counter[username] = 0
        print(Fore.GREEN + "Akun berhasil dibuat. Silakan login.")
        for i in range(3):
            print("Loading.", end='\r')
            time.sleep(0.3)
            print("Loading..", end='\r')
            time.sleep(0.3)
            print("Loading...", end='\r')
            time.sleep(0.3)
        time.sleep(0.5)
        login()

def biaya_spin(saldo, member):
    if member:
        diskon = 0.5
    else:
        diskon = 1.0

    if saldo >= 10_000_000:
        return int(500_000 * diskon)
    elif saldo >= 5_000_000:
        return int(250_000 * diskon)
    elif saldo >= 1_000_000:
        return int(100_000 * diskon)
    elif saldo >= 500_000:
        return int(50_000 * diskon)
    elif saldo >= 100_000:
        return int(25_000 * diskon)
    elif saldo >= 50_000:
        return int(10_000 * diskon)
    else:
        return int(5_000 * diskon)

def main(user):
    while True:
        print(Fore.BLUE + "\nMenu:")
        print("1. Pinjam duit")
        print("2. Setor saldo")
        print("3. Withdraw")
        print("4. Main judi")
        print("5. Cek saldo")
        print("6. Beli Member Slot VIP (Rp.150.000)")
        print("7. Logout")
        pilihan = input("Pilih (1-7): ")

        if pilihan == '1':
            jumlah = int(input("Pinjam berapa?: "))
            bunga = int(jumlah * 0.1)
            total = jumlah + bunga
            saldo_user[user] += jumlah
            pinjaman_user[user] += total
            print(Fore.GREEN + f"Saldo sekarang: Rp.{saldo_user[user]:,} | Total tagihan: Rp.{pinjaman_user[user]:,}")

        elif pilihan == '2':
            setor = int(input("Mau setor berapa? "))
            saldo_user[user] += setor
            print(Fore.GREEN + f"Saldo lu sekarang: Rp.{saldo_user[user]:,}")

        elif pilihan == '3':
            if random.random() < 0.2:
                print(Fore.RED + "Sistem error bang, withdraw gagal. Coba lagi kapan-kapan!")
            else:
                print(Fore.GREEN + f"Withdraw sukses. Duit lu Rp.{saldo_user[user]:,} dikirim (padahal boong).")
                saldo_user[user] = 0

        elif pilihan == '4':
            saldo = saldo_user[user]
            if jackpot_counter[user] >= 3:
                print(Fore.RED + "Akun lu terlalu hoki, diblokir sistem sementara.")
                continue

            print(Fore.YELLOW + "== EVENT MERDEKA SLOT!! ==")
            print("🎉 Peluang menang katanya naik (padahal kagak)")

            spin_input = input("Spin berapa kali? (atau ketik 'allin'): ")
            if spin_input == 'allin':
                cost = biaya_spin(saldo, member_user[user])
                total_spin = min(10, saldo // cost)
                print(Fore.MAGENTA + f"Lu allin {total_spin}x, siap miskin.")
            else:
                total_spin = int(spin_input)

            for i in range(1, total_spin + 1):
                print("Muter slot...")
                time.sleep(0.3)
                cost = biaya_spin(saldo_user[user], member_user[user])
                if saldo_user[user] < cost:
                    print(Fore.RED + "Saldo ga cukup!")
                    break

                if saldo_user[user] < 5_000_000:
                    hasil = random.choices(["ZONK", "MENANG", "JACKPOT", "PHP_JACKPOT"], weights=[30, 50, 10, 10])[0]
                else:
                    hasil = random.choices(["ZONK", "MENANG", "JACKPOT", "PHP_JACKPOT"], weights=[80, 15, 2, 3])[0]

                saldo_user[user] -= cost

                if hasil == "ZONK":
                    print(Fore.RED + f"[SPIN {i}] ❌ ZONK -Rp.{cost:,} | Saldo: Rp.{saldo_user[user]:,}")
                elif hasil == "MENANG":
                    menang = random.choice([5000, 10000, 20000])
                    saldo_user[user] += menang
                    print(Fore.GREEN + f"[SPIN {i}] ✅ Menang kecil +Rp.{menang:,} | Saldo: Rp.{saldo_user[user]:,}")
                elif hasil == "JACKPOT":
                    saldo_user[user] += 100_000
                    jackpot_counter[user] += 1
                    print(Fore.MAGENTA + f"[SPIN {i}] 🎰 JACKPOT +Rp.100.000 | Saldo: Rp.{saldo_user[user]:,}")
                elif hasil == "PHP_JACKPOT":
                    print(Fore.YELLOW + f"[SPIN {i}] 🎰 JACK—eh... ZONK WKWKWK | Saldo: Rp.{saldo_user[user]:,}")

            print(Fore.CYAN + f"\nSaldo akhir: Rp.{saldo_user[user]:,}")

        elif pilihan == '5':
            clear()
            print(Fore.CYAN + "==============================")
            print(Fore.CYAN + "        🏧 ATM SLOT JAHANAM")
            print(Fore.CYAN + "==============================")
            time.sleep(0.5)
            print(Fore.YELLOW + f"\n👤 USERNAME : {user}")
            print(Fore.YELLOW + f"💰 SALDO    : Rp.{saldo_user[user]:,}")
            print(Fore.YELLOW + f"📄 TAGIHAN  : Rp.{pinjaman_user[user]:,}\n")
            print(Fore.CYAN + "==============================")
            bayar = input(Fore.LIGHTBLUE_EX + "\nMau bayar tagihan? (ya/tidak): ").lower()
            if bayar == 'ya':
                jumlah_bayar = int(input("Bayar berapa?: "))
                if jumlah_bayar > saldo_user[user]:
                    print(Fore.RED + "Duit lu gak cukup bego!")
                else:
                    saldo_user[user] -= jumlah_bayar
                    pinjaman_user[user] = max(0, pinjaman_user[user] - jumlah_bayar)
                    print(Fore.GREEN + f"Bayar sukses! Sisa tagihan: Rp.{pinjaman_user[user]:,}")
            input(Fore.LIGHTBLACK_EX + "\nTekan ENTER untuk kembali...")
            clear()

        elif pilihan == '6':
            if saldo_user[user] >= 150_000:
                saldo_user[user] -= 150_000
                member_user[user] = True
                print(Fore.GREEN + "Lu sekarang member slot VIP (padahal ngaruhnya dikit)")
            else:
                print(Fore.RED + "Duit lu kurang buat jadi member anjing.")

        elif pilihan == '7':
            print(Fore.YELLOW + "Logout sukses!")
            time.sleep(1)
            clear()
            login()

login()

