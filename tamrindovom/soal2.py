
n = int(input())
copy = n
j = 0

while n > 0:
    ragham = n % 10
    j = j + ragham ** 3
    n = n // 10

print(j == copy)
