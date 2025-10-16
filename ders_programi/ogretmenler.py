import json
import os

DATA_FILE = "ogretmenler.json"

def load_ogretmenler():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_ogretmenler(ogretmenler):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(ogretmenler, f, ensure_ascii=False, indent=4)

def menu():
    ogretmenler = load_ogretmenler()

    while True:
        print("\n=== Öğretmenler Menüsü ===\n")
        print("1) Yeni Öğretmen Ekle")
        print("2) Öğretmenleri Görüntüle")
        print("3) Geri Dön")

        secim = input("Seçiminiz (1-3): ").strip()

        if secim == "1":
            ad = input("Öğretmen adı: ")
            brans = input("Branşı: ")
            ogretmenler.append({"ad": ad, "brans": brans})
            save_ogretmenler(ogretmenler)
            print(f"{ad} adlı öğretmen eklendi ve kaydedildi.")
        elif secim == "2":
            if not ogretmenler:
                print("Henüz öğretmen eklenmedi.")
            else:
                print("\nKayıtlı Öğretmenler:")
                for o in ogretmenler:
                    print(f"- {o['ad']} ({o['brans']})")
        elif secim == "3":
            print("Ders Programı menüsüne dönülüyor...")
            break
        else:
            print("Geçersiz seçim!")
