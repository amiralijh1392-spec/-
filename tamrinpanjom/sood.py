adadha = input().split()

for i in range(len(adadha)):
    adadha[i] = int(adadha[i])

kam = adadha[0]
sood = 0

for i in range(1, len(adadha)):
    if adadha[i] - kam > sood:
        sood = adadha[i] - kam

    if adadha[i] < kam:
        kam = adadha[i]

print(sood)