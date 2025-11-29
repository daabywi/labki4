stopnie = ("Szeregowy","Kapral","Sierżancie","Porucznik","Kapitan","Major","Pułkownik",)
ilość_stopni = len(stopnie)
major_index = stopnie.index("Major")
pulkownik_wstepowanie = "Pułkownik" in stopnie
print("Ilość stopni wojskowych:", ilość_stopni)
print("Indeks 'Major':", major_index)
print("Czy 'Pułkownik' jest w krotce?", pulkownik_wstepowanie)