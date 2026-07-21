i = 0
x = []
x.append(int(input()))
while i< 10:
    print(f"N[{i}] = {x[i]}")
    i+=1
    x.append(x[i-1]*2)