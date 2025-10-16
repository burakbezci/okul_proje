import json
import os

DATA_FILE = "dersler.json"

def load_dersler():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_dersler(dersler):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(dersler, f, ensure_ascii=False, indent=4)

def menu():
    dersler = load_dersler()

    while True:
        print("\n=== Dersler Menüsü ===\n")
        print("1) Yeni Ders Ekle")
        print("2) Mevcut Dersleri Görüntüle")
        print("3) Geri Dön")

        secim = input("Seçiminiz (1-3): ").strip()

        if secim == "1":
            ad = input("Dersin adı: ")
            ogretmen = input("Dersi veren öğretmen: ")
            dersler.append({"ad": ad, "ogretmen": ogretmen})
            save_dersler(dersler)
            print(f"{ad} dersi eklendi ve kaydedildi.")
        elif secim == "2":
            if not dersler:
                print("Henüz eklenmiş ders yok.")
            else:
                print("\nKayıtlı Dersler:")
                for d in dersler:
                    print(f"- {d['ad']} (Öğretmen: {d['ogretmen']})")
        elif secim == "3":
            print("Ders Programı menüsüne dönülüyor...")
            break
        else:
            print("Geçersiz seçim!")