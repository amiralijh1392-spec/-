
n = input().split()
aval = int(n[0])
akhar = int(n[len(n)-1])

for i in range(aval, akhar+1):
   if str(i) not in n:
      print(i)

