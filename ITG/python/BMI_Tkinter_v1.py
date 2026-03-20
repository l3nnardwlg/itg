from tkinter import *

def buttonBerechnenClick():
    # Übernahme der Daten
    gewicht = float(entryGewicht.get())
    groesse = float(entryGroesse.get())
    # Verarbeitung der Daten
    bmi = gewicht / (groesse * groesse)
    bmiAnzeige = str(round(bmi * 10) / 10)
    # Anzeige des BMI-Werts
    labelBMI.config(text=bmiAnzeige)
    
    # Bebmi bestimmung tipp da 
    if bmi < 17:
        tipp = 'Untergewicht'
    elif 17 <= bmi < 23:
        tipp = 'Normalgewicht'
    elif 23 <= bmi < 25:
        tipp = 'Übergewicht'
    else:
        tipp = 'Sehr schwer '
    
    # bmi tipp anzeig
    labelBMItipp.config(text=tipp)

# Fenster
Fenster = Tk()
Fenster.title('BMI')
Fenster.geometry('258x210')
# Label mit Aufschrift Gewicht
labelGewicht = Label(master=Fenster, bg='#FFCFC9', text='Gewicht in kg:')
labelGewicht.place(x=54, y=24, width=100, height=27)
# Entry für das Gewicht
entryGewicht = Entry(master=Fenster, bg='white')
entryGewicht.place(x=164, y=24, width=40, height=27)
# Label mit Aufschrift Größe
labelGroesse = Label(master=Fenster, bg='#FFCFC9', text='Größe in m:')
labelGroesse.place(x=54, y=64, width=100, height=27)
# Entry für die Größe
entryGroesse = Entry(master=Fenster, bg='white')
entryGroesse.place(x=164, y=64, width=40, height=27)
# Button zum Berechnen
buttonBerechnen = Button(master=Fenster, bg='#FBD975', text='berechnen', command=buttonBerechnenClick)
buttonBerechnen.place(x=54, y=104, width=100, height=27)
# Label mit Aufschrift BMI-Wert
labelBMIWert = Label(master=Fenster, bg='#D5E88F', text='BMI-Wert:')
labelBMIWert.place(x=54, y=144, width=100, height=27)
# Label für den BMI-Wert
labelBMI = Label(master=Fenster, bg='gray', text='')
labelBMI.place(x=164, y=144, width=40, height=27)
# Label für den BMI-Tipp
labelBMItipp = Label(master=Fenster, bg='yellow', text='')
labelBMItipp.place(x=54, y=180, width=150, height=27)
# Aktivierung des Fensters
Fenster.mainloop()