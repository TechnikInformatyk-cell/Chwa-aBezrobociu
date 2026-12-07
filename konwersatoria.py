import json
import random
from pathlib import Path

plik = Path("zakupy.json")

if plik.exists():
    produkty = json.loads(plik.read_text(encoding="utf-8"))
else:
    produkty = []

budzet = float(input("Podaj swój budżet (zł): "))

def dodaj_produkt():
    nazwa = input("Podaj nazwę produktu: ")
    cena = float(input("Podaj cenę produktu (zł): "))
    return {"nazwa": nazwa, "cena": cena}

while True:
    wybor = input("Dodać produkt? (t/n): ").lower()
    if wybor != "t":
        break
    produkty.append(dodaj_produkt())

def generator(lista):
    for produkt in lista:
        yield produkt["cena"]

suma = sum(generator(produkty))

print("\n--- TWOJA LISTA ZAKUPÓW ---")

for p in produkty:
    print(p["nazwa"], "-", p["cena"], "zł")

print("\nLiczba produktów:", len(produkty))
print("Łączny koszt:", round(suma, 2), "zł")
print("Pozostały budżet:", round(budzet - suma, 2), "zł")

if produkty:
    najdrozszy = max(produkty, key=lambda p: p["cena"])
    najtanszy = min(produkty, key=lambda p: p["cena"])
    print("Najdroższy produkt:", najdrozszy["nazwa"])
    print("Najtańszy produkt:", najtanszy["nazwa"])

if suma > budzet:
    print("Uwaga! Przekroczono budżet!")
    if suma - budzet > 20:
        print("Przekroczenie jest większe niż 20 zł!")
else:
    print("Świetnie! Mieścisz się w budżecie!")

print("Losowa wskazówka:", random.choice([
    "Sprawdź, czy masz kupon rabatowy!",
    "Poszukaj produktu w promocji!",
    "Nie kupuj niepotrzebnych rzeczy!"
]))

plik.write_text(
    json.dumps(produkty, ensure_ascii=False, indent=4),
    encoding="utf-8"
)
