print("CALCOLATORE MEDIA UNIVERSITARIA")

voto1 = float(input("Inserisci il primo voto: "))
cfu1 = int(input("Inserisci i CFU del primo esame: "))

voto2 = float(input("Inserisci il secondo voto: "))
cfu2 = int(input("Inserisci i CFU del secondo esame: "))

media = (voto1 * cfu1 + voto2 * cfu2) / (cfu1 + cfu2)

print("La tua media ponderata è:", round(media, 2))
print("La tua base di laurea è:", round(media * 110 / 30, 2))