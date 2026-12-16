# Filmu un spēļu katalogs v0.1 (B variants - Tkinter)

import tkinter as tk  # Importē Tkinter bibliotēku grafiskā interfeisa (GUI) izveidei
from tkinter import messagebox  # Importē ziņojumu lodziņu moduli no Tkinter

# Vienota krāsu palete
FONS = "#1e1e2e"          # Galvenais loga un etiķešu fons
LAUKA_FONS = "#2a2a3c"    # Ievades lauku un saraksta fons
TEKSTS = "#f5f5f5"        # Galvenā teksta krāsa
POGAS_FONS = "#4a6cf7"    # Pogas fons
POGAS_TEKSTS = "#ffffff"  # Pogas teksta krāsa
POGAS_AKTIVA = "#3856d6"  # Pogas krāsa uzspiežot
IEZIME_FONS = "#4a6cf7"   # Izvēlētās rindas fons sarakstā

# Definē sākotnējo datu sarakstu (katalogu), kurā glabājas vārdnīcas (dictionaries) ar filmu un spēļu datiem
katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"},
    {"nosaukums": "Cyberpunk 2077", "tips": "Spēle", "zanrs": "RPG", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "Inception", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 10, "statuss": "Pabeigts"},#pievienoju filmu Inception
    {"nosaukums": "Baldur's Gate 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"}#pievienoju spēli Baldur's Gate 3
]


# Funkcija, kas atjaunina saraksta loga saturu, ņemot datus no "katalogs" saraksta
def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)  # Iztīra visu esošo saraksta lodziņa saturu no sākuma līdz beigām
    for ieraksts in katalogs:  # Cikls, kas iet cauri katram elementam (ierakstam) katalogā
        # Izveido formatētu teksta rīku no ieraksta nosaukuma, tipa un vērtējuma
        teksts = f"{ieraksts['nosaukums']} ({ieraksts['tips']}) - {ieraksts['vertejums']}/10"
        saraksta_logs.insert(tk.END, teksts)  # Ievieto izveidoto tekstu saraksta lodziņa beigās

# Funkcija, kas nolasa datus no ievades laukiem un pievieno jaunu ierakstu katalogam
def pievienot_ierakstu():
    n = ievade_nosaukums.get()  # Iegūst ievadīto tekstu no nosaukuma ievades lauka
    t = tips_var.get()  # Iegūst izvēlēto tipu ("Filma" vai "Spēle") no mainīgā
    z = ievade_zanrs.get()  # Iegūst ievadīto žanru no attiecīgā lauka
    v = int(ievade_vertejums.get())  # Iegūst vērtējumu un pārveido to par veselu skaitli (int)
    s = ievade_statuss.get()  # Iegūst ievadīto statusu

    # Pievieno jaunu vārdnīcu ar iegūtajiem datiem uz kataloga saraksta beigām
    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    # Notīra ievades laukus pēc ieraksta pievienošanas
    ievade_nosaukums.delete(0, tk.END)
    tips_var.set("Filma")  # Atgriež tipa izvēlni uz noklusējuma vērtību
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    ievade_statuss.delete(0, tk.END)
    atjaunot_sarakstu()  # Izsauc funkciju, lai atjauninātu saraksta skatu ekrānā

# Izveido galveno lietotnes loga objektu
logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.1")  # Uzstāda logam virsrakstu
logs.geometry("450x500")  # Uzstāda loga izmērus (platums x augstums)
logs.configure(bg=FONS)  # Uzstāda galvenā loga fona krāsu

# Izveido un novieto virsraksta uzrakstu logā
tk.Label(logs, text="Mans katalogs", bg=FONS, fg=TEKSTS).pack()

# Izveido saraksta lodziņu (Listbox), kurā attēlosies ieraksti
saraksta_logs = tk.Listbox(logs, width=55, height=10)
saraksta_logs.pack(pady=5)  # Novieto lodziņu logā ar nelielu atstarpi augšpusē/apakšpusē

# Izveido ievades lauku un etiķeti nosaukumam
tk.Label(logs, text="Nosaukums:").pack()
ievade_nosaukums = tk.Entry(logs)
ievade_nosaukums.pack()

# Izveido izvēlni (OptionMenu) tipa izvēlei ("Filma" vai "Spēle")
tk.Label(logs, text="Tips (Filma/Spēle):").pack()
tips_var = tk.StringVar(value="Filma")   # Nosaka noklusējuma vērtību
izvelne = tk.OptionMenu(logs, tips_var, "Filma", "Spēle") # Izveido izvēles izvēlni
izvelne.pack()

# Izveido ievades lauku un etiķeti žanram
tk.Label(logs, text="Žanrs:").pack()
ievade_zanrs = tk.Entry(logs)
ievade_zanrs.pack()

# Izveido ievades lauku un etiķeti vērtējumam
tk.Label(logs, text="Vērtējums (0-10):").pack()
ievade_vertejums = tk.Entry(logs)
ievade_vertejums.pack()

# Izveido ievades lauku un etiķeti statusam
tk.Label(logs, text="Statuss (Pabeigts/Plānots):").pack()
ievade_statuss = tk.Entry(logs)
ievade_statuss.pack()

# Izveido pogu "Pievienot", kas nospiežot izsauc funkciju pievienot_ierakstu
tk.Button(logs, text="Pievienot", command=pievienot_ierakstu).pack(pady=10)

atjaunot_sarakstu()  # Sākotnēji aizpilda saraksta lodziņu ar esošajiem datiem, kad programma palaižas
logs.mainloop()  # Uzsāk programmas galveno cilpu (tur logu atvērtu un reaģē uz lietotāja darbībām)