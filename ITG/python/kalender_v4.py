import tkinter as tk
from datetime import datetime
tage = [
    "Montag", "Dienstag", "Mittwoch",
    "Donnerstag", "Freitag", "Samstag", "Sonntag"
]
monate = [
    "Januar", "Februar", "März", "April",
    "Mai", "Juni", "Juli", "August",
    "September", "Oktober", "November", "Dezember"
]
def get_today_info():
    today = datetime.now()
    wochentag = tage[today.weekday()]
    monat = monate[today.month - 1]
    kalenderwoche = today.isocalendar().week
    datum = today.strftime("%d.%m.%Y")
    return wochentag, monat, kalenderwoche, datum
root = tk.Tk()
root.title("Heute")
root.geometry("300x200")
root.resizable(False, True)
wochentag, monat, kw, datum = get_today_info()
tk.Label(root, text=" ", font=("Arial", 14, "bold")).pack(pady=10)
tk.Label(root, text=f"Datum: {datum}", font=("Arial", 11)).pack()
tk.Label(root, text=f"Wochentag: {wochentag}", font=("Arial", 11)).pack()
tk.Label(root, text=f"Monat: {monat}", font=("Arial", 11)).pack()
tk.Label(root, text=f"Kalenderwoche:  {kw}", font=("Arial", 11)).pack()

root.mainloop()
