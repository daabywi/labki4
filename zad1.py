
Moja_lista = [1, 17, 3, 5, 3, 4, 86, 90, 2, 21]


pierwszy_element = Moja_lista[0]
print("pierwszy element:", pierwszy_element)

ostatni_element = Moja_lista[-1]
print("ostatni element:", ostatni_element)


dlugosc_listy = len(Moja_lista)
print("dlugosc listy:", dlugosc_listy)


najwieksza_wartosc = max(Moja_lista)
print("najwieksza wartosc w liscie:", najwieksza_wartosc)


najmniejsza_wartosc = min(Moja_lista)
print("najmniejsza wartosc w liscie:", najmniejsza_wartosc)


suma_elementow = sum(Moja_lista)
print("suma elementow listy:", suma_elementow)


posortowana_lista = sorted(Moja_lista)
print("posortowana lista:", posortowana_lista)


Moja_lista.append(6)
print("po append(6):", Moja_lista)



usunięty_element = Moja_lista.pop()
print(f"po pop (usuniecie ostatniego elementu {usunięty_element}):", Moja_lista)


Moja_lista.reverse()
print("po reverse:", Moja_lista)


Lista1 = [1, 2, 3]
Lista2 = [4, 5, 6]
Lista_polaczona = Lista1 + Lista2
print("po laczeniu list Lista1 i Lista2:", Lista_polaczona)


Lista_mnozona = Lista1 * 5
print("lista1 powtorzona 5 razy:", Lista_mnozona)


wycinek_1 = Moja_lista[:3]
print("wycinek od poczatku do 3:", wycinek_1)


wycinek_2 = Moja_lista[2:]
print("wycinek od 2 do konca:", wycinek_2)


wycinek_3 = Moja_lista[0:4:2]
print("wycinek od 0 do 4 z krokiem 2:", wycinek_3)


wycinek_4 = Moja_lista[::-1]
print("odwrocona lista:", wycinek_4)