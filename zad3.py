imie=input("Podaj imie: ")
print("Witaj",imie)
wiek=input("Podaj swoj wiek: ")
print("Twoj wiek to",wiek)
nazwisko=input("Podaj  nazwisko: ")
print("Twoje inicjaly to",imie[0],nazwisko[0])

chain=input("Podaj lancuch: ")
for i in range(5):
    print(chain)

chain1 = input("Podaj lancuch 1: ")
chain2 = input("Podaj lancuch 2: ")
chain3 = chain1+chain2
print(chain3)

half1 = chain1[:len(chain1) // 2]
half2 = chain2[len(chain2) // 2:]
nowy_chain = half1 + half2

print("Nowy lancuch:", nowy_chain)