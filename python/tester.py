from random import *
#größte zahl von allen Zufallszahlen im Array
n = int(input("Maximalwert: "))
a = list(range(0,n))
for i in range(0,n):
    a[i] = randint(0,n-1)
print(a)
print("Größte Zahl:", max(a))