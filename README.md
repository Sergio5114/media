# Calcolatore della media universitaria

Progetto Python per registrare esami universitari, calcolare la **media ponderata sui CFU** e stimare la **base di laurea in centodecimi**. Include una versione da terminale e una con interfaccia grafica Tkinter.

Il mio primo progetto pubblicato su GitHub, realizzato per esercitarmi con Python, Git e lo sviluppo di applicazioni.

## Funzionalità (versione 4.0)

- Inserimento di esami con nome, voto (18-30) e CFU positivi.
- Calcolo automatico di media ponderata, CFU totali e base di laurea indicativa.
- Salvataggio e recupero degli esami nel file locale `esami.json`.
- **Interfaccia grafica (`app.py`)** con campi, tabella e pulsanti per aggiungere ed eliminare esami.
- **Interfaccia da terminale (`main.py`)** con menu per aggiungere esami e visualizzare la media.

## Requisiti

- Python 3 con supporto Tkinter per l'interfaccia grafica.
- Nessuna dipendenza Python esterna: si usano moduli della libreria standard.
- Su macOS, se Python è installato tramite Homebrew e Tkinter manca, installare il pacchetto Tkinter corrispondente alla versione di Python. Per Python 3.15: `brew install python-tk@3.15`.

## Come avviare il progetto

Scarica o clona il repository e apri un terminale nella cartella `media`.

**Applicazione grafica:**

```bash
python3 app.py
```

**Versione da terminale:**

```bash
python3 main.py
```

Nell'app grafica, inserisci nome, voto e CFU, poi clicca **Aggiungi esame**. Seleziona una riga della tabella per eliminarla con **Elimina esame selezionato**.

## Esempio di calcolo

| Esame | Voto | CFU |
| --- | ---: | ---: |
| Analisi Matematica | 28 | 12 |
| Informatica | 30 | 9 |
| Fisica | 25 | 6 |

**Media ponderata:** 28,00/30  
**Base di laurea indicativa:** 102,67/110

Formula: `media = somma(voto * CFU) / somma(CFU)`; `base = media * 110 / 30`.

La base di laurea è indicativa e non comprende eventuali bonus, punti della prova finale o regole specifiche dell'ateneo. La versione attuale non gestisce il 30 e lode.

## File principali

| File | Descrizione |
| --- | --- |
| `app.py` | Applicazione grafica Tkinter |
| `main.py` | Programma da terminale |
| `README.md` | Documentazione |
| `.gitignore` | Esclusione dei file locali dal controllo versione |
| `esami.json` | Dati degli esami creati localmente, non da pubblicare |

## Privacy

Gli esami sono salvati sul dispositivo in `esami.json`. Il file è escluso dai nuovi commit tramite `.gitignore`. Non aggiungere manualmente il file al repository pubblico.

## Prossimi miglioramenti

- Modifica degli esami già registrati.
- Gestione configurabile del 30 e lode.
- Distribuzione come applicazione macOS avviabile dal Finder.

## Autore

**Sergio Huaman**  
Studente di Ingegneria Informatica, Università di Pavia.
