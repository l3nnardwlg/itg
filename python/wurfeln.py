from random import randint

print("100 mal würfeln ")
n= 100
a = list(range(0,n))
s = 0
eins = 0
zwei = 0
drei= 0
vier = 0
fünf = 0
sechs = 0
for i in range(0,n):
    a[i] = randint(1,6)

print("Einsen", a.count(1))
print("Zweien", a.count(2))
print("Dreien", a.count(3))
print("Vieren", a.count(4))
print("Fünfen", a.count(5))
print("Sechsen", a.count(6))
#print(a)

print("andere methode")

#andere methode
w = [0]*7
print(w)

for i in range (0,100):
    z = randint(1,6)
    w[z] = w[z]+1


for i in range(1,7):
    print(i, w[i])
print(w)
print("Einsen", w[1])
print("Zweien", w[2])
print("Dreien", w[3])
print("Vieren", w[4])
print("Fünfen", w[5])
print("Sechsen", w[6])
