i = 0
notas = [100, 50, 20, 10, 5, 2, 1]
saque = int(input())
count = 0
print(saque)
while saque > 0:
    while saque>=notas[i]:
        saque -= notas[i]
        count+=1
    print(f"{count} nota(s) de R$ {notas[i]},00")
    i+=1
    count = 0
while i<=6:
    print(f"{count} nota(s) de R$ {notas[i]},00")
    i+=1