import json
import os

DATA_FILE = "siniflar.json"

def load_siniflar():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_siniflar(siniflar):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(siniflar, f, ensure_ascii=False, indent=4)

def menu():
    siniflar = load_siniflar()

    while True:
        print("\n=== Derslikler ve Sınıflar Menüsü ===\n")
        print("1) Yeni Sınıf Ekle")
        print("2) Sınıfları Görüntüle")
        print("3) Geri Dön")

        secim = input("Seçiminiz (1-3): ").strip()

        if secim == "1":
            ad = input("Sınıf adı (örnek: 9/A): ")
            kapasite = input("Sınıf kapasitesi: ")
            siniflar.append({"ad": ad, "kapasite": kapasite})
            save_siniflar(siniflar)
            print(f"{ad} sınıfı eklendi ve kaydedildi.")
        elif secim == "2":
            if not siniflar:
                print("Henüz sınıf eklenmedi.")
            else:
                print("\nKayıtlı Sınıflar:")
                for s in siniflar:
                    print(f"- {s['ad']} (Kapasite: {s['kapasite']})")
        elif secim == "3":
            print("Ders Programı menüsüne dönülüyor...")
            break
        else:
            print("Geçersiz seçim!")