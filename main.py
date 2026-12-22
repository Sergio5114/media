print("=== CALCOLATORE MEDIA UNIVERSITARIA ===")

esami = []

while True:
    nome = input("\nNome dell'esame (oppure 'fine'): ")

    if nome.lower() == "fine":
        break

    try:
        voto = int(input("Voto (18-30): "))
        cfu = int(input("CFU: "))

        if voto < 18 or voto > 30:
            print("Errore: il voto deve essere tra 18 e 30.")
            continue

        if cfu <= 0:
            print("Errore: i CFU devono essere positivi.")
            continue

        esami.append((nome, voto, cfu))
        print("Esame aggiunto!")

    except ValueError:
        print("Errore: inserisci numeri validi.")

if len(esami) > 0:
    totale_pesato = sum(voto * cfu for nome, voto, cfu in esami)
    totale_cfu = sum(cfu for nome, voto, cfu in esami)

    media = totale_pesato / totale_cfu
    base_laurea = media * 110 / 30

    print("\n=== RISULTATI ===")

    for nome, voto, cfu in esami:
        print(f"{nome}: {voto}/30 - {cfu} CFU")

    print(f"\nCFU totali: {totale_cfu}")
    print(f"Media ponderata: {media:.2f}/30")
    print(f"Base di laurea: {base_laurea:.2f}/110")

else:
    print("Nessun esame inserito.")