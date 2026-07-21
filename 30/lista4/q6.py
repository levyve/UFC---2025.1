x = float(input())
i = 0
n = []
while i < 100:
    n.append(x)
    print("N[{}] = {:.4f}".format(i,x))
    x = x/2
    i+=1