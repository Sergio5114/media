import json
import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path

# Cartella permanente dei dati su macOS
CARTELLA_DATI = Path.home() / "Library" / "Application Support" / "MediaUniversitaria"

CARTELLA_DATI.mkdir(parents=True, exist_ok=True)

FILE_ESAMI = CARTELLA_DATI / "esami.json"

# Importa automaticamente gli esami della versione precedente
VECCHIO_FILE = Path(__file__).resolve().parent / "esami.json"

if not FILE_ESAMI.exists() and VECCHIO_FILE.exists():
    import shutil
    shutil.copy2(VECCHIO_FILE, FILE_ESAMI)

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
        indicatore_media.config(text=f"{media:.2f}/30")
        indicatore_cfu.config(text=str(totale_cfu))
        indicatore_laurea.config(text=f"{base:.2f}/110")
        
    else:
        indicatore_media.config(text="--")
        indicatore_cfu.config(text="0")
        indicatore_laurea.config(text="--")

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

def modifica_esame():
    selezione = tabella.selection()

    if not selezione:
        messagebox.showwarning(
            "Attenzione",
            "Seleziona prima un esame."
        )
        return

    indice = int(selezione[0])
    esame = esami[indice]

    finestra_modifica = tk.Toplevel(finestra)
    finestra_modifica.title("Modifica esame")
    finestra_modifica.geometry("420x350")
    finestra_modifica.resizable(False, False)
    finestra_modifica.transient(finestra)
    finestra_modifica.grab_set()
    finestra_modifica.configure(bg=BLU_NOTTE)

    ttk.Label(
        finestra_modifica,
        text="Nome esame"
    ).pack(pady=5)

    campo_nome = ttk.Entry(finestra_modifica)
    campo_nome.insert(0, esame["nome"])
    campo_nome.pack()

    ttk.Label(
        finestra_modifica,
        text="Voto"
    ).pack(pady=5)

    campo_voto = ttk.Entry(finestra_modifica)
    campo_voto.insert(0, str(esame["voto"]))
    campo_voto.pack()

    ttk.Label(
        finestra_modifica,
        text="CFU"
    ).pack(pady=5)

    campo_cfu = ttk.Entry(finestra_modifica)
    campo_cfu.insert(0, str(esame["cfu"]))
    campo_cfu.pack()

    def salva_modifica():
        nuovo_nome = campo_nome.get().strip()

        try:
            nuovo_voto = int(campo_voto.get())
            nuovi_cfu = int(campo_cfu.get())
        except ValueError:
            messagebox.showerror(
                "Errore",
                "Voto e CFU devono essere numeri interi."
            )
            return

        if not nuovo_nome or not 18 <= nuovo_voto <= 30 or nuovi_cfu <= 0:
            messagebox.showerror(
                "Errore",
                "Controlla nome, voto (18-30) e CFU positivi."
            )
            return

        precedente = esami[indice].copy()

        esami[indice] = {
            "nome": nuovo_nome,
            "voto": nuovo_voto,
            "cfu": nuovi_cfu
        }

        if not salva_esami():
            esami[indice] = precedente
            return

        aggiorna_tabella()
        finestra_modifica.destroy()

    ttk.Button(
        finestra_modifica,
        text="Salva modifiche",
        command=salva_modifica
    ).pack(pady=15)

def elimina_esame():
    selezione = tabella.selection()

    if not selezione:
        messagebox.showwarning(
            "Attenzione",
            "Seleziona un esame da eliminare."
        )
        return

    indice = int(selezione[0])
    esame = esami[indice]

    conferma = messagebox.askyesno(
        "Conferma eliminazione",
        f"Vuoi davvero eliminare l'esame {esame['nome']}?"
    )

    if not conferma:
        return

    esame_eliminato = esami.pop(indice)

    if not salva_esami():
        esami.insert(indice, esame_eliminato)
        return

    aggiorna_tabella()

    messagebox.showinfo(
        "Operazione completata",
        "Esame eliminato correttamente."
    )

# Finestra principale
finestra = tk.Tk()
finestra.title("Media Universitaria")

# Colori dell'applicazione
BLU_NOTTE = "#101827"
BLU = "#2563EB"
AZZURRO = "#38BDF8"
BIANCO = "#F8FAFC"

# Aspetto della finestra
finestra.configure(bg=BLU_NOTTE)
finestra.geometry("850x650")

# Stile grafico
stile = ttk.Style()
stile.theme_use("clam")

# Etichette
stile.configure(
    "TLabel",
    background=BLU_NOTTE,
    foreground=BIANCO,
    font=("Helvetica", 12)
)

# Pulsanti
stile.configure(
    "TButton",
    font=("Helvetica", 12, "bold"),
    padding=12,
    background=BLU,
    foreground=BIANCO
)

stile.map(
    "TButton",
    background=[("active", "#1D4ED8")]
)

# Tabella
stile.configure(
    "Treeview",
    background="#1E293B",
    foreground=BIANCO,
    fieldbackground="#1E293B",
    rowheight=34,
    font=("Helvetica", 12)
)

stile.configure(
    "Treeview.Heading",
    background=BLU,
    foreground=BIANCO,
    font=("Helvetica", 12, "bold")
)

stile.map(
    "Treeview",
    background=[("selected", BLU)],
    foreground=[("selected", BIANCO)]
)

# Campi di inserimento
stile.configure(
    "TEntry",
    padding=8
)

# Contenitori
stile.configure(
    "TFrame",
    background=BLU_NOTTE
)

esami = carica_esami()

titolo = ttk.Label(
    finestra,
    text="MEDIA UNIVERSITARIA",
    font=("Helvetica", 25, "bold"),
    foreground=AZZURRO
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
    height=6
)

for colonna in ("Nome", "Voto", "CFU"):
    tabella.heading(colonna, text=colonna)

tabella.column("Nome", width=300)
tabella.column("Voto", width=100, anchor="center")
tabella.column("CFU", width=100, anchor="center")

tabella.pack(pady=10, padx=20, fill="x")

# Contenitore dei pulsanti
pulsanti = ttk.Frame(finestra)
pulsanti.pack(pady=15)

# Pulsante modifica
ttk.Button(
    pulsanti,
    text="Modifica esame",
    command=modifica_esame
).grid(row=0, column=0, padx=10)

# Pulsante elimina
ttk.Button(
    pulsanti,
    text="Elimina esame",
    command=elimina_esame
).grid(row=0, column=1, padx=10)

# Dashboard dei risultati
dashboard = ttk.Frame(finestra)
dashboard.pack(pady=15)

def crea_indicatore(titolo, colonna):
    contenitore = ttk.Frame(dashboard)
    contenitore.grid(row=0, column=colonna, padx=25)

    ttk.Label(
        contenitore,
        text=titolo,
        font=("Helvetica", 11)
    ).pack()

    valore = ttk.Label(
        contenitore,
        text="--",
        font=("Helvetica", 19, "bold"),
        foreground=AZZURRO
    )
    valore.pack(pady=5)

    return valore

indicatore_media = crea_indicatore("MEDIA", 0)
indicatore_cfu = crea_indicatore("CFU TOTALI", 1)
indicatore_laurea = crea_indicatore("BASE LAUREA", 2)

# Compatibilità con la funzione esistente

aggiorna_tabella()

finestra.mainloop()