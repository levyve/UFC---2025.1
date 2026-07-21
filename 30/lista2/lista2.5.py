n = 1
soma = 0
while n!=0:
    n = int(input())
    if n == 0:
        break
    if n%2 !=0:
        n+=1
    if n%2 == 0:
        soma = n+n+n+n+n+2+4+6+8
        print(soma)
        soma = 0

#while(True):
#    b = 0
#    sum = 0
#    x=int(input())
#    if(x==0):
#        break
#    if(x%2!=0):
#        x+=1
#    for a in range(5):
#        sum=sum+x
#        x=x+2
#    print(sum)