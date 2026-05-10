import json

DOSYA = "gorevler.json"

def yukle():
    try:
        with open(DOSYA, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def kaydet(gorevler):
    with open(DOSYA, "w", encoding="utf-8") as f:
        json.dump(gorevler, f, ensure_ascii=False, indent=4)

def menu():
    print("\n===== GOREV YONETIM SISTEMI =====")
    print("1 - Gorev Ekle")
    print("2 - Gorevleri Listele")
    print("3 - Gorev Tamamla")
    print("4 - Gorev Sil")
    print("5 - Istatistik")
    print("6 - Cikis")

gorevler = yukle()

while True:
    menu()
    secim = input("Secim yap: ")

    if secim == "1":
        gorev = input("Gorev gir: ")
        gorevler.append({"gorev": gorev, "durum": "devam"})
        kaydet(gorevler)
        print("Gorev eklendi!")

    elif secim == "2":
        print("\n--- GOREVLER ---")
        if not gorevler:
            print("Hic gorev yok")
        else:
            for i, g in enumerate(gorevler):
                print(f"{i+1}. {g['gorev']} - {g['durum']}")

    elif secim == "3":
        num = int(input("Tamamlanan gorev numarasi: ")) - 1
        if 0 <= num < len(gorevler):
            gorevler[num]["durum"] = "tamamlandi"
            kaydet(gorevler)
            print("Gorev tamamlandi!")

    elif secim == "4":
        num = int(input("Silinecek gorev numarasi: ")) - 1
        if 0 <= num < len(gorevler):
            silinen = gorevler.pop(num)
            kaydet(gorevler)
            print(f"Silindi: {silinen['gorev']}")

    elif secim == "5":
        toplam = len(gorevler)
        tamamlanan = len([g for g in gorevler if g["durum"] == "tamamlandi"])
        print("\n--- ISTATISTIK ---")
        print("Toplam Gorev:", toplam)
        print("Tamamlanan:", tamamlanan)
        print("Devam Eden:", toplam - tamamlanan)

    elif secim == "6":
        print("Cikis yapiliyor...")
        break

    else:
        print("Gecersiz secim")
