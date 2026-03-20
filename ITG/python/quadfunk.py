from tkinter import * 

Fenster = Tk()
Fenster.title('Quadratische Funktion')
Fenster.geometry('250x310')
Fenster.config(bg='#FFCFC9')
Fenster.resizable(0,0)


#a
Label_a = Label(master=Fenster, bg='#FFCFC9', text='Zahl A')
Label_a.place(x=10, y=25, width=35, height=30)
entry_a = Entry(master=Fenster, bg='snow', text='')
entry_a.place(x=60, y=25, width=100, height=30)
#b
Label_b = Label(master=Fenster, bg='#FFCFC9', text='Zahl B')
Label_b.place(x=10, y=70, width=35, height=30)
entry_b = Entry(master=Fenster, bg='snow', text='')
entry_b.place(x=60, y=70, width=100, height=30)
#c
Label_c = Label(master=Fenster, bg='#FFCFC9', text='Zahl C')
Label_c.place(x=10, y=120, width=35, height=30)
entry_c = Entry(master=Fenster, bg='snow', text='')
entry_c.place(x=60, y=120, width=100, height=30)


#button berech 
Button.Berechnen = Button(master=Fenster, bg='#FFB6B3', text='Berechnen')
Button.Berechnen.place(x=60, y=170, width=100, height=30)   
#label x1
Label_x1 = Label(master=Fenster, bg='snow', text='X1=')
Label_x1.place(x=10, y=220, width=30, height=30)
Label_x1ausgabe = Label(master=Fenster, bg='snow', text='')
Label_x1ausgabe.place(x=50, y=220, width=50, height=30)   
#label x2
Label_x2 = Label(master=Fenster, bg='snow', text='X2=')
Label_x2.place(x=130, y=220, width=30, height=30)
Label_x2ausgabe = Label(master=Fenster, bg='snow', text='')
Label_x2ausgabe.place(x=170, y=220, width=50, height=30)  
#error
Label_error = Label(master=Fenster, bg='snow', text='')
Label_error.place(x=20, y=270, width=200, height=30)


Fenster.mainloop() 