import json
from pathlib import Path

# Il file JSON viene salvato nella cartella del programma
FILE_ESAMI = Path(__file__).resolve().parent / "esami.json"


def carica_esami():
    if FILE_ESAMI.exists():
        try:
            with open(FILE_ESAMI, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Errore nella lettura degli esami.")
    return []


def salva_esami(esami):
    with open(FILE_ESAMI, "w", encoding="utf-8") as file:
        json.dump(esami, file, indent=4, ensure_ascii=False)


def mostra_media(esami):
    if not esami:
        print("Non hai ancora registrato esami.")
        return

    totale_pesato = sum(e["voto"] * e["cfu"] for e in esami)
    totale_cfu = sum(e["cfu"] for e in esami)

    media = totale_pesato / totale_cfu
    base_laurea = media * 110 / 30

    print("\n=== I TUOI ESAMI ===")

    for esame in esami:
        print(f'{esame["nome"]}: {esame["voto"]}/30 - {esame["cfu"]} CFU')

    print(f"\nCFU totali: {totale_cfu}")
    print(f"Media ponderata: {media:.2f}/30")
    print(f"Base di laurea: {base_laurea:.2f}/110")


# Avvio del programma
esami = carica_esami()

print("=== CALCOLATORE MEDIA UNIVERSITARIA 3.0 ===")

while True:
    print("\n1. Aggiungi un esame")
    print("2. Visualizza media")
    print("3. Esci")

    scelta = input("\nScegli un'opzione: ")

    if scelta == "1":
        nome = input("Nome dell'esame: ").strip()

        if not nome:
            print("Il nome non può essere vuoto.")
            continue

        try:
            voto = int(input("Voto (18-30): "))
            cfu = int(input("CFU: "))

            if not 18 <= voto <= 30:
                print("Il voto deve essere tra 18 e 30.")
                continue

            if cfu <= 0:
                print("I CFU devono essere positivi.")
                continue

            esame = {
                "nome": nome,
                "voto": voto,
                "cfu": cfu
            }

            esami.append(esame)
            salva_esami(esami)

            print("Esame salvato correttamente!")

        except ValueError:
            print("Errore: inserisci numeri validi.")
        except OSError:
            print("Errore nel salvataggio del file.")

    elif scelta == "2":
        mostra_media(esami)

    elif scelta == "3":
        print("Arrivederci, Sergio!")
        break

    else:
        print("Opzione non valida.")