n = int(input())
j = 0
while n >= 10:
    j = 0
    while n > 0:
        j = j + (n%10)
        n = n//10
    n = j
print(n)
