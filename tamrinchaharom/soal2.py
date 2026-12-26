def tedad_tekrar(adad, shomare):
    tedad = 0

    for i in range(len(adad)):
        if adad[i] == shomare:
            tedad += 1

    return tedad


def moratab_sazi(adad):
    natije = []

    for i in range(len(adad)):
        vojod = False

        for j in range(len(natije)):
            if adad[i] == natije[j]:
                vojod = True

        if vojod == False:
            natije.append(adad[i])

    for i in range(len(natije)):
        for j in range(len(natije) - 1):
            if tedad_tekrar(adad, natije[j]) < tedad_tekrar(adad, natije[j + 1]):
                komaki = natije[j]
                natije[j] = natije[j + 1]
                natije[j + 1] = komaki

    return natije

#----------------------------------------------------------------------------------------------


tedad = int(input())
reshte = input()

adad = []
shomare = ""

for harf in reshte:
    if harf != " ":
        shomare += harf
    else:
        adad.append(int(shomare))
        shomare = ""

adad.append(int(shomare))

natije = moratab_sazi(adad)

for i in range(len(natije)):
    print(natije[i], end=" ")