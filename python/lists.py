from random import *

n = int(input("Länge des Arrays: "))
a = list(range(0,n))
print(a)
for i in range(0,n):
    a[i] = 0
print(a)

# Malfolge der 3
for i in range(0,n):
    a[i] = 3*i
print("Malfolge der 3 \n",a)

# Malfolge der 3 rekursiv
a[0] = 0
for i in range(1,n):
    a[i] = a[i-1]+3
print("Malfolge der 3 rekursiv\n",a)

# Aufgaben:
# 1. Malfolge der 5
a[0] = 0
for i in range(1,n):
    a[i] = a[i-1]+5
print("Malfolge der 5 rekursiv\n",a)

# 2. 2^n (Zweierpotenzen)
n = int(input("Länge des Arrays: "))
a = list(range(n))
a[0] = 1
for i in range(1,n):
    a[i] = a[i-1]*2
print("Zweierpotenzen\n",a)

# 3. n! (n Fakultät)
n = int(input("Anzahl der Fakultäten: "))
a = list(range(n))
a[0] = 1
for i in range(1,n):
    a[i] = a[i-1]*i
print("Fakultäten\n",a)

# 4. Folge von (n-1) ... 0 (z.B. [4,3,2,1,0])
#rückwerts ausgeben
n = int(input("Länge des Arrays: "))
a = list(range(0,n))
a.reverse()
print(a)

# 5. Folge ganzzahliger Zufallszahlen im Intervall [0,n)
n = int(input("Länge des Arrays: "))
a = list(range(0,n))
for i in range(0,n):
    a[i] = randint(0,n-1)
print(a)

# 6. größte Zahl des Zufallszahlenfeldes
n = int(input("Maximalwert: "))
a = list(range(0,n))
for i in range(0,n):
    a[i] = randint(0,n-1)
print(a)
print("Größte Zahl:", max(a))



# 7. Summe aller Zahlen im Feld
n = int(input("Maximalwert, und anzahl: "))
a = list(range(0,n))
s = sum(a)
for i in range(0,n):
    a[i] = randint(0,n-1)
print(a)
print("Größte Zahl:", max(a))
print("Summe aller Zahlen:", s)


#GIG

#GECODED IS GEIL
