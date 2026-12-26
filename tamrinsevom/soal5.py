a = input()
b = input()

if a[::-1] == b:
    print('yes')
else:
    print('no')

if a == a[::-1]:
    print('yes')
else:
    print('no')
