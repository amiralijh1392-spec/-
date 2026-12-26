a = int(input())
shomarande = []
j = 0
for i in range (1 , a):
    if a % i == 0:
        shomarande.append(i)
for b in shomarande[ : : 1]:
    j = j + b
if j == a:
    print('yes')
else:
    print('no')
    
    
