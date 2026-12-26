matn = input()

peyda = False

for harf in matn:
    tedad = 0

    for x in matn:
        if x == harf:
            tedad = tedad + 1

    if tedad == 1:
        print(harf)
        peyda = True
        break

if peyda == False:
    print("None")