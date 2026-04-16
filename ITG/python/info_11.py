from tkinter import *
from sympy import symbols, Eq, solve, sympify

x = symbols("x")


def umwandeln(text):
    text = text.replace(" ", "")
    neu = ""

    for i, zeichen in enumerate(text):
        if zeichen == "x" and i > 0 and (text[i - 1].isdigit() or text[i - 1] == ")"):
            neu += "*x"
        else:
            neu += zeichen

    return neu


def loese_gleichung():
    try:
        eingabe = gleichung_entry.get()
        eingabe = umwandeln(eingabe)

        if "=" in eingabe:
            links, rechts = eingabe.split("=", 1)
            gleichung = Eq(sympify(links), sympify(rechts))
            loesung = solve(gleichung, x)
        else:
            ausdruck = sympify(eingabe)
            loesung = solve(ausdruck, x)

        ergebnis_label.config(text="Lösung: " + str(loesung))
    except Exception:
        ergebnis_label.config(text="Bitte z.B. 7x+3=2 eingeben")


fenster = Tk()
fenster.title("Gleichungen lösen")
fenster.geometry("300x180")

Label(fenster, text="Gleichung:").pack(pady=10)

gleichung_entry = Entry(fenster, width=25)
gleichung_entry.pack()

Button(fenster, text="Lösen", command=loese_gleichung).pack(pady=10)

ergebnis_label = Label(fenster, text="")
ergebnis_label.pack(pady=10)

fenster.mainloop()






