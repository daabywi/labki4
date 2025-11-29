zakupy = {
    "jabłka": 5.50,
    "banany": 3.20,
    "mleko": 2.80,
    "chleb": 1.50,
    "masło": 4.00,
    "ser": 7.30}
for artykul, cena in zakupy.items():
    print(f"{artykul}: {cena} PLN")
suma = sum(zakupy.values())
print(f"Podsumowanie: {suma} PLN")