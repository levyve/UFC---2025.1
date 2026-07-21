n = int(input())
i = 0
j= 0
soma = 0
while i<n:
    x, y = map(int, input().split())
    if x>y:
        j = y+1
        while j < x:
            if j%2 != 0:
                soma+=j
            j+=1
    if x<y:
        j = x+1
        while j < y:
            if j%2 != 0:
                soma+=j
            j+=1
    print(soma)
    soma = 0
    i+=1