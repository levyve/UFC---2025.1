i = 0
x = []
while i<100:
    x.append(float(input()))
    if x[i] <= 10:
        print(f"X[{i}] = {x[i]}")
    i +=1