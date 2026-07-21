i = 0
j = 19
n = []
N = []
while i < 20:
    n.append(int(input()))
    i+=1
i = 0
while i < 20:
    N.append(n[j])
    print(f"N[{i}] = {N[i]}")
    i+=1
    j-=1