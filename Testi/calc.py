import tkinter as tk
from tkinter import ttk


def aprekinat(darbiba):
    # Nolasa abus ievades laukus un pārvērš tekstu skaitļos.
    try:
        pirmais = float(pirma_ievade.get().replace(",", "."))
        otrais = float(otra_ievade.get().replace(",", "."))
    except ValueError:
        rezultats.config(text="Ievadi divus skaitļus, piemēram, 5 un 2,5.")
        return

    if darbiba == "+":
        vertiba = pirmais + otrais
    elif darbiba == "-":
        vertiba = pirmais - otrais
    elif darbiba == "*":
        vertiba = pirmais * otrais
    else:
        # Pirms dalīšanas pārbauda dalītāju.
        if otrais == 0:
            rezultats.config(text="Ar nulli dalīt nedrīkst.")
            return
        vertiba = pirmais / otrais

    rezultats.config(text=f"Rezultāts: {vertiba}")


# Izveido logu un ievades laukus.
logs = tk.Tk()
logs.title("Kalkulators")

saturs = ttk.Frame(logs, padding=16)
saturs.pack(fill="both", expand=True)

ttk.Label(saturs, text="Pirmais skaitlis").grid(row=0, column=0, sticky="w")
pirma_ievade = ttk.Entry(saturs)
pirma_ievade.grid(row=1, column=0, sticky="ew", pady=(0, 8))

ttk.Label(saturs, text="Otrais skaitlis").grid(row=2, column=0, sticky="w")
otra_ievade = ttk.Entry(saturs)
otra_ievade.grid(row=3, column=0, sticky="ew", pady=(0, 12))

# Katra poga nodod aprēķina funkcijai savu darbības zīmi.
pogas = ttk.Frame(saturs)
pogas.grid(row=4, column=0, sticky="ew")
for darbiba in ("+", "-", "*", "/"):
    ttk.Button(
        pogas, text=darbiba, width=5,
        command=lambda zime=darbiba: aprekinat(zime),
    ).pack(side="left", fill="x", expand=True, padx=2)

rezultats = ttk.Label(saturs, text="Rezultāts", wraplength=260)
rezultats.grid(row=5, column=0, sticky="w", pady=(12, 0))

saturs.columnconfigure(0, weight=1)
pirma_ievade.focus_set()

# Uztur logu atvērtu un apstrādā klikšķus.
logs.mainloop()
