i = 0
j = 0
par = []
impar = []
num = []
while i<15:
    num.append(int(input()))
    i+=1
i=0
while i<15:
    if num[i]%2 == 0:
        par.append(num[i])
    else:
        impar.append(num[i])
    i+=1
i=0
while i<5 and i<len(par):
    print(f"par[{i}] = {par[i]}")
    i+=1
i=0
while i<len(impar):
        print(f"impar[{j}] = {impar[i]}")
        i+=1
        j+=1
        if j>4:
             j=0
i = 0
j = 0
if len(par) > 5:
    par = par[5:]
    while i<len(par):
            print(f"par[{j}] = {par[i]}")
            i+=1
            j+=1
            if j>4:
                 j=0