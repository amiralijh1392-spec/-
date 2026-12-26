a = str(input())
b = str(input())
a = list(a)
b = list(b)

t = 0
for i in a:
    if i in b:
        t += 1
        b.remove(i)

if t == len(a) and len(b) == 0:
     print('yes')
else:
    print('no')
