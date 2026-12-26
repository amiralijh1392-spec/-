n = int(input())
j = 0
p = 1

while n > 0:
    ragham = n % 10

    if ragham != 0:
        j = j + ragham * p
        p = p * 10

    n = n // 10

print(j)