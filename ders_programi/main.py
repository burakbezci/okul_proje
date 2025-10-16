from . import bilgiler, dersler, ogretmenler, siniflar, ogrenciler

def _stub_menu(baslik: str):
    print(f">>> {baslik}: Bu bölüm için içerik yakında eklenecek.")

def ders_programi_menu():
    while True:
        print("\n=== Ders Programı Modülü ===\n")
        print("1) Bilgiler (Ders ve Zaman Ayarları)")
        print("2) Dersler")
        print("3) Öğretmenler")
        print("4) Derslikler ve Sınıflar")
        print("5) Öğrenciler")
        print("6) Raporlar")
        print("7) Geri Dön")

        secim = input("\nSeçiminiz (1-7): ").strip()

        if secim == "1":
            bilgiler.menu()
        elif secim == "2":
            dersler.menu()
        elif secim == "3":
            ogretmenler.menu()
        elif secim == "4":
            siniflar.menu()
        elif secim == "5":
             ogrenciler.menu()
        elif secim == "6":
            _stub_menu("Raporlar")
        elif secim == "7":
            print("Ana menüye dönülüyor...")
            break
        else:
            print("Geçersiz seçim! Lütfen tekrar deneyin.")
