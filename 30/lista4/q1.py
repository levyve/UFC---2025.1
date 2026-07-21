i = 0
x = []
while i<10:
    try:
        x.append(int(input()))
    except:
        x.append(0)
    if x[i] <= 0:
        x[i] = 1
    print(f"X[{i}] = {x[i]}")
    i +=1