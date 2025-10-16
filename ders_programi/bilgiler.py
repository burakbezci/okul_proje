def menu():
    while True:
        print("\n=== Ders ve Zaman Ayarları ===\n")
        print("1) Ders Sürelerini Belirle")
        print("2) Öğle Arası Ayarla")
        print("3) Günlük Ders Sayısı")
        print("4) Geri Dön")

        secim = input("Seçiminiz (1-4): ").strip()

        if secim == "1":
            sure = input("Her ders kaç dakika sürecek? ")
            print(f"Ders süresi {sure} dakika olarak ayarlandı.")
        elif secim == "2":
            mola = input("Öğle arası kaç dakika olacak? ")
            print(f"Öğle arası {mola} dakika olarak ayarlandı.")
        elif secim == "3":
            gun = input("Bir günde kaç ders olacak? ")
            print(f"Günlük {gun} ders olarak ayarlandı.")
        elif secim == "4":
            print("Ders Programı menüsüne dönülüyor...")
            break
        else:
            print("Geçersiz seçim!")
