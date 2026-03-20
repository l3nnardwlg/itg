from tkinter import *
import datetime
x = datetime.datetime.now() 
# Erzeugung des Fensters
Fenster = Tk()
Fenster.title('Kalender')
Fenster.geometry('180x130')
# Label für die Anzeige der Daten
labelMonat = Label(master=Fenster, text=(x.strftime("%B")), fg='white', bg='gray', font=('Arial', 16))
labelMonat.place(x=10, y=5, width=165, height=20)
labelTag = Label(master=Fenster, text=(x.strftime("%d")), fg='red', bg='#FFCFC9', font=('Arial', 40))
labelTag.place(x=10, y=30, width=75, height=85)
labelMonat = Label(master=Fenster, text=(x.strftime("%m")), fg='red', bg='#FFCFC9', font=('Arial', 40))
labelMonat.place(x=100, y=30, width=75, height=85)
labelWochentag = Label(master=Fenster, text='')
labelWochentag.place(x=60, y=115, width=60, height=30)
# Aktivierung des Fensters
Fenster.mainloop()

