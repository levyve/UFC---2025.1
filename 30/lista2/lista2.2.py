cod = 0
alcol = 0
gas = 0
die = 0
while cod != 4:
    cod = int(input())
    if cod ==1:
        alcol+=1
    if cod ==2:
        gas+=1
    if cod ==3:
        die+=1
print("MUITO OBRIGADO")
print("Alcool:",alcol)
print("Gasolina:",gas)
print("Diesel:",die)