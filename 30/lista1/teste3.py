N = int(input())
mes= 0
anos=0
while N >=365:
    N-=365
    anos+=1
while N>=30:
    N -=30
    mes+=1
    if mes>=12:
        mes-=12
print(f"{anos} ano(s)\n{mes} mes(es)\n{N} dia(s)")