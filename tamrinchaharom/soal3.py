def barrasi(adad, tedad, k):
    for i in range(tedad):
        for j in range(i + 1, tedad):
            if adad[i] + adad[j] == k:
                return "Yes"

    return "No"


#-------------------------------------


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

k = int(input())

natije = barrasi(adad, tedad, k)

print(natije)