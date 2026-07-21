t = int(input())
i = 0
n = 1000
count = 0
N = []
while i<n:
    if count==t:
        count = 0
    N.append(count)
    print(f"N[{i}] = {N[i]}")
    count+=1
    i+=1