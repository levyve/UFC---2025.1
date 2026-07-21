i = 0
n = int(input())
x = input().split()
x = list(map(int, x))
while i<n:
    try:
        if x[i] < aux:
            aux = x[i]
            posicao = i
    except:
        aux = x[i]
        posicao = i
    i+=1
print(f"Menor valor: {aux}")
print(f"Posicao: {posicao}")