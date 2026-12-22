# Calcolatore della media universitaria

Un semplice programma Python per registrare gli esami universitari, calcolare la **media ponderata sui CFU** e stimare la **base di laurea in centodecimi**.

Questo è il mio primo progetto pubblicato su GitHub, sviluppato per esercitarmi con Python e Git.

## Funzionalità (versione 3.0)

- Aggiunta di un numero illimitato di esami, con nome, voto e CFU.
- Controllo dei voti numerici da 18 a 30 e dei CFU positivi.
- Calcolo della media ponderata e della base di laurea indicativa.
- Salvataggio automatico degli esami in `esami.json`.
- Recupero degli esami salvati alla riapertura del programma.
- Menu testuale per aggiungere esami, visualizzare i risultati e uscire.

## Requisiti

- Python 3.
- Nessuna libreria esterna: il progetto usa solo moduli della libreria standard di Python.

## Come eseguirlo

1. Scarica o clona il repository `Sergio5114/media`.
2. Apri un terminale nella cartella del progetto.
3. Avvia il programma:

   ```bash
   python3 main.py
   ```

4. Scegli `1` per aggiungere un esame, `2` per vedere la media oppure `3` per uscire.

## Esempio

| Esame | Voto | CFU |
| --- | ---: | ---: |
| Analisi Matematica | 28 | 12 |
| Informatica | 30 | 9 |
| Fisica | 25 | 6 |

Con questi dati, la media ponderata è **28,00/30** e la base indicativa è **102,67/110**.

La formula utilizzata è:

**Media ponderata = somma(voto × CFU) / somma(CFU)**

**Base indicativa = media ponderata × 110 / 30**

La base di laurea è una stima: non include punti della prova finale o eventuali regole specifiche dell'ateneo. La versione attuale non gestisce il 30 e lode.

## Privacy dei dati

Gli esami sono salvati localmente nel file `esami.json`. Il file è elencato in `.gitignore` per evitare che venga aggiunto ai nuovi commit Git. Non pubblicare manualmente dati personali.

## Possibili sviluppi

- Gestione del 30 e lode secondo regole configurabili.
- Modifica ed eliminazione degli esami.
- Interfaccia grafica per macOS.

## Autore

**Sergio Huaman**  
Studente di Ingegneria Informatica, Università di Pavia.
