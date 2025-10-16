from lisans import check_license
from ders_programi.main import ders_programi_menu

def ogrenci_listesi_yukle_ve_goster():
    ogrenciler = [101, 102, 103, 104, 105, 106]
    print("\nÖğrenci Listesi:")
    print(ogrenciler)

def kelebek_sistemi():
    print("\nKelebek Sistemi çalışıyor (örnek)...")

def menu():
    if not check_license():
        print("Lisans geçersiz veya bulunamadı!")
        return
    print("Lisans geçerli. Program çalışıyor...")

    while True:
        print("\n=== Okul Asistanı ===\n")
        print("1) Öğrenci Listesini Yükle / Göster")
        print("2) Kelebek Sistemi ile Gruplara Ayır")
        print("3) Ders Programı Oluştur")
        print("4) Çıkış")

        sec = input("Seçiminiz (1-4): ").strip()

        if sec == "1":
            ogrenci_listesi_yukle_ve_goster()
        elif sec == "2":
            kelebek_sistemi()
        elif sec == "3":
            ders_programi_menu()
        elif sec == "4":
            print("Çıkılıyor..."); break
        else:
            print("Geçersiz seçim!")

if __name__ == "__main__":
    menu()
