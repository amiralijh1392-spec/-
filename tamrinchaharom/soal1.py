def moratab_sazi(adad, tedad):
    for i in range(tedad):
        for j in range(tedad - 1):
            if adad[j] > adad[j + 1]:
                komaki = adad[j]
                adad[j] = adad[j + 1]
                adad[j + 1] = komaki

    return adad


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

natije = moratab_sazi(adad, tedad)

for i in range(tedad):
    print(natije[i], end=" ")