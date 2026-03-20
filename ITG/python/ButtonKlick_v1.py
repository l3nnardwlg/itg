from tkinter import *

# Ereignisbehandlung
def buttonWeiterClick():
    stand = int(labelZahl.cget('text'))
    stand = stand + 1
    labelZahl.config(text=str(stand))

def buttonZurueckClick():
    stand = int(labelZahl.cget('text'))
    stand = stand - 1
    labelZahl.config(text=str(stand))
    
def buttonNullClick():
    stand = int(labelZahl.cget('text'))
    stand = stand -stand
    labelZahl.config(text=str(stand))



# GUI-Objekte
# Fenster
Fenster = Tk()
Fenster.title('Zähler')
Fenster.geometry('200x125')
Fenster.resizable(width=False, height=False)

# Label
labelZahl = Label(master=Fenster, text='0', bg='gray', font=('Arial', 36))
labelZahl.place(x=5, y=5, width=190, height=80)
# Button
buttonZurueck = Button(master=Fenster, text='zurück', bg='#FFCFC9', command=buttonZurueckClick)
buttonZurueck.place(x=5, y=90, width=60, height=30)
buttonNull = Button(master=Fenster, text='Null', bg='#FBD975', command=buttonNullClick)
buttonNull.place(x=70, y=90, width=60, height=30)
buttonWeiter = Button(master=Fenster, text='weiter', bg='#D5E88F', command=buttonWeiterClick)
buttonWeiter.place(x=135, y=90, width=60, height=30)
# Aktivierung des Fensters
Fenster.mainloop()