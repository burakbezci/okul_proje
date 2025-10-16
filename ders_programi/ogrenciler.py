import pandas as pd
import os

def ogrencileri_yukle(dosya_yolu="ogrenciler.xlsx"):
    """Excel dosyasından öğrenci listesi yükler."""
    if not os.path.exists(dosya_yolu):
        print(f"Hata: {dosya_yolu} dosyası bulunamadı!")
        return []

    try:
        df = pd.read_excel(dosya_yolu)
        if "Numara" not in df.columns or "Ad Soyad" not in df.columns or "Sınıf" not in df.columns:
            print("Hata: Excel dosyasında 'Numara', 'Ad Soyad' ve 'Sınıf' sütunları bulunmalı!")
            return []

        ogrenciler = df.to_dict(orient="records")
        print(f"{len(ogrenciler)} öğrenci başarıyla yüklendi.")
        return ogrenciler
    except Exception as e:
        print("Excel okuma hatası:", e)
        return []

def ogrencileri_goster(ogrenciler):
    """Yüklenen öğrencileri tablo halinde gösterir."""
    if not ogrenciler:
        print("Henüz öğrenci bulunmuyor.")
        return

    print("\n=== Öğrenci Listesi ===")
    for ogr in ogrenciler:
        print(f"{ogr['Numara']} - {ogr['Ad Soyad']} ({ogr['Sınıf']})")

def menu():
    """Öğrenci işlemleri menüsü"""
    while True:
        print("\n=== Öğrenciler Menüsü ===\n")
        print("1) Excel'den Öğrencileri Yükle")
        print("2) Öğrencileri Görüntüle")
        print("3) Geri Dön")

        secim = input("Seçiminiz (1-3): ").strip()

        if secim == "1":
            ogrenciler = ogrencileri_yukle()
        elif secim == "2":
            try:
                ogrenciler = ogrencileri_yukle()
                ogrencileri_goster(ogrenciler)
            except:
                print("Önce Excel dosyasını yükleyin.")
        elif secim == "3":
            print("Ders Programı menüsüne dönülüyor...")
            break
        else:
            print("Geçersiz seçim!")