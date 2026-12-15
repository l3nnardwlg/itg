from random import *
n = 6
a = list(range(0,n))
#jede zahl nur einmal nutzen
for i in range(0,n): 
    while True:
        r = randint(1,49)
        if r not in a:
            a[i] = r
            break
a.sort()
print(a)
