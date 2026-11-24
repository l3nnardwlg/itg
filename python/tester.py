from random import *

n = int(input("Maximalwert, und anzahl: "))
a = list(range(0,n))
s = sum(a)
for i in range(0,n):
    a[i] = randint(0,n-1)
print(a)
print("Größte Zahl:", max(a))
print("Summe aller Zahlen:", s)