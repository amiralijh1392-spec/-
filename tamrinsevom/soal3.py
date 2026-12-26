n = int(input())
l =[]
for i in range(n):
    t = 0
    a = str(input())
    a = list(a)
    for i in a:
        t = t+1
    l.append(t)
for i in l[ : : ]:
    print(i)
    
