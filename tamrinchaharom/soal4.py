def tekrar(adad, tedad):
    for i in range(tedad):
        for j in range(i):
            if adad[i] == adad[j]:
                return adad[i]

    return "Nadarim"

#-----------------------------------------------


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

natije = tekrar(adad, tedad)

print(natije)
