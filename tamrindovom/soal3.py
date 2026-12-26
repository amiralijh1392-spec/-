
a = int(input())
l = []

for n in range(1, a+1):
    copy = n
    j = 0

    while n > 0:
        ragham = n % 10
        j = j + ragham ** 3
        n = n // 10

    if j == copy:
        l.append(copy)

for k in l:
    print(k)
