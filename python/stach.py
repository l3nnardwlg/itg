#aufgabe 1
n = int(input("Gebe die länge ein: "))
a = list(range(0,n))
a[0] = 2

for i in range(0,n): 
    a[i] = a[i-1]*3

print (a)

#aufgabe 2

a = [12, 4, 7, 19, 3, 8]
s = sum(a)
m = sum(a)/len(a)
print("maximum ist",max(a))
print("minimum ist:",min(a))
print("Summe ist: ",s)
print("Mittelwert ist: ",m) 


#aufgabe 3 

# wir gehen zeile für zeile wir fangen an mit einer lsite von index 0-5 dann setzen wir den wert vom ersten elemtn mit index = auf 1 und sagen jetzt in der range von index 1 bis 6 machen wir: 
# der wert für den aktuellen index ist der wert vom index davor + den aktuellen index sprich bei 4 gehen wir eins zurück holen uns die letzte zahal das is bei der folge dann wir starten bei i 0 mit 1 dann gehen wir bei i 1 einen zurück holen uns die eins rechenen plus 1 dann gehen wir zur zwei holen uns die eins gehen zum aktuellen i und rechnen zwei dazu bei i3 holen wir uns die drei von i2 und rechnen 3 dazu und immer so weiter bis wir bei 6 sind 
# dann in der nächsten zeile drehene wr einal die gnze kette um 
# jetzt geben wir alles rückwerts aus also den a[6] dann a[5] dann a[4] dann a[3] bis wir am ende sind. (wir geben es nicht aus wir drehen es in der psicherung nur um )
# jetzt printen wir diese rückwerts liste 
# jetzt ürinten wrir die summe 
# als etztes printen wir den mittelwert (summe / anzahl( ))
# a[0]= 1 jetzt 1+1 = 2 dann 2+2 


#test 2 ab hier ------------

n = int(input("Gib die array länge ein: "))
a = list(range(0,n))
a[0] = 5
for i in range(1,n):
    a[i] = a[i-1]*2

print(a)

#aufgabe 2
from random import * 
n = int(input("Gib die array länge ein: "))
a = list(range(0,n))

for i in range(0,n):
    a[i] = randint(1,100)

print(a)
print(max(a))
print(min(a))
print(sum(a))
print(sum(a)/len(a))


a.reverse()

print(a)


# aufgabe 3 
#print 2 4 8 14 22 32
# 82
# 13.666666666666666

