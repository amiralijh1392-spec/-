n = int(input())

i = 1
while i <= n:

    spaces = 2 * (n - i) - 1

    if i == n:
        print("*" * (2 * n - 1))
    else:
        print("*" * i, end="")
        print(" " * spaces, end="")
        print("*" * i)

    i = i + 1
