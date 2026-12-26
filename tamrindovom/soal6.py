n = int(input())
l = []

for i in range(n):
    a = int(input())

    if a not in l:
        l.append(a)

for k in l:
    print(k)