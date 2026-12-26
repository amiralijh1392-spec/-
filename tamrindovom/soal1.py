n = input()
i = int(input())
a = input()


j = ""

for k in range(len(n)):
    if k == len(n) - i:
        j = j + a
    else:
        j = j + n[k]

print(int(j))