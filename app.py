import json
import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path

FILE_ESAMI = Path(__file__).resolve().parent / "esami.json"


def carica_esami():
    if FILE_ESAMI.exists():
        try:
            with open(FILE_ESAMI, "r", encoding="utf-8") as file:
                dati = json.load(file)
            if isinstance(dati, list):
                return dati
        except (OSError, json.JSONDecodeError):
            messagebox.showwarning(
                "Attenzione",
                "Impossibile leggere gli esami salvati."
            )
    return []


def salva_esami():
    try:
        with open(FILE_ESAMI, "w", encoding="utf-8") as file:
            json.dump(esami, file, indent=4, ensure_ascii=False)
        return True
    except OSError:
        messagebox.showerror("Errore", "Impossibile salvare gli esami.")
        return False


def aggiorna_tabella():
    for elemento in tabella.get_children():
        tabella.delete(elemento)

    for indice, esame in enumerate(esami):
        tabella.insert(
            "",
            tk.END,
            iid=str(indice),
            values=(esame["nome"], esame["voto"], esame["cfu"])
        )

    totale_cfu = sum(e["cfu"] for e in esami)

    if totale_cfu > 0:
        totale_pesato = sum(e["voto"] * e["cfu"] for e in esami)
        media = totale_pesato / totale_cfu
        base = media * 110 / 30

        risultato.config(
            text=f"Media: {media:.2f}/30 | Base: {base:.2f}/110 | CFU: {totale_cfu}"
        )
    else:
        risultato.config(text="Nessun esame registrato")


def aggiungi_esame():
    nome_esame = nome.get().strip()

    if not nome_esame:
        messagebox.showerror("Errore", "Inserisci il nome dell'esame.")
        return

    try:
        voto_esame = int(voto.get())
        cfu_esame = int(cfu.get())
    except ValueError:
        messagebox.showerror("Errore", "Voto e CFU devono essere numeri interi.")
        return

    if not 18 <= voto_esame <= 30:
        messagebox.showerror("Errore", "Il voto deve essere tra 18 e 30.")
        return

    if cfu_esame <= 0:
        messagebox.showerror("Errore", "I CFU devono essere positivi.")
        return

    esami.append({
        "nome": nome_esame,
        "voto": voto_esame,
        "cfu": cfu_esame
    })

    if not salva_esami():
        esami.pop()
        return

    aggiorna_tabella()

    nome.delete(0, tk.END)
    voto.delete(0, tk.END)
    cfu.delete(0, tk.END)

    nome.focus_set()


def elimina_esame():
    selezione = tabella.selection()

    if not selezione:
        messagebox.showwarning("Attenzione", "Seleziona un esame.")
        return

    indice = int(selezione[0])
    esame = esami.pop(indice)

    if not salva_esami():
        esami.insert(indice, esame)
        return

    aggiorna_tabella()


# Finestra principale
finestra = tk.Tk()
finestra.title("Media Universitaria")
finestra.geometry("700x550")

esami = carica_esami()

titolo = ttk.Label(
    finestra,
    text="Calcolatore Media Universitaria",
    font=("Arial", 20, "bold")
)
titolo.pack(pady=15)

campi = ttk.Frame(finestra)
campi.pack(pady=10)

ttk.Label(campi, text="Nome esame").grid(row=0, column=0, padx=5)
ttk.Label(campi, text="Voto").grid(row=0, column=1, padx=5)
ttk.Label(campi, text="CFU").grid(row=0, column=2, padx=5)

nome = ttk.Entry(campi, width=30)
nome.grid(row=1, column=0, padx=5)

voto = ttk.Entry(campi, width=10)
voto.grid(row=1, column=1, padx=5)

cfu = ttk.Entry(campi, width=10)
cfu.grid(row=1, column=2, padx=5)

ttk.Button(
    finestra,
    text="Aggiungi esame",
    command=aggiungi_esame
).pack(pady=10)

tabella = ttk.Treeview(
    finestra,
    columns=("Nome", "Voto", "CFU"),
    show="headings",
    height=10
)

for colonna in ("Nome", "Voto", "CFU"):
    tabella.heading(colonna, text=colonna)

tabella.column("Nome", width=300)
tabella.column("Voto", width=100, anchor="center")
tabella.column("CFU", width=100, anchor="center")

tabella.pack(pady=10, padx=20, fill="both", expand=True)

ttk.Button(
    finestra,
    text="Elimina esame selezionato",
    command=elimina_esame
).pack(pady=10)

risultato = ttk.Label(
    finestra,
    text="",
    font=("Arial", 14, "bold")
)
risultato.pack(pady=15)

aggiorna_tabella()

finestra.mainloop()