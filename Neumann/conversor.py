import string

print("     ///////////////////////////////////////////////     ")
print("       Escolha um tipo numérico para converter                ")
print("     [1]Decimal [2]Binário [3]Octal [4]HexaDecimal           ")

teste = "Insira o tipo numérico a ser convertido: ["
teste2 = " ]"
espaço = len(teste)*"a"

## o len serve pro "]" não sumir, o /r volta pro inicio da frase e o end impede de o print passar pra próxima linha,
#assim o input começa dentro do "[]"

print(espaço,teste2,"\r",teste,end="")
try:
    num=int(input(''))
    if num<1 or num>4:
        print("Insira um dos números que representa os tipos numéricos, 1 a 4. Este cálculo irá dar erro")
except:
    print("insira o número que representa o tipo numérico (oque está entre >[x]<)")


teste = "Insira o tipo numérico para qual será convertido: ["
teste2 = " ]"
espaço = len(teste)*"a"

print(espaço,teste2,"\r",teste,end="")

try:
    num2=int(input(''))
    if num2<1 or num2>4:
        print("Insira um dos números que representa os tipos numéricos, 1 a 4. Este cálculo irá dar erro")
except:
    print("insira o número que representa o tipo numérico (oque está entre >[x]<)")
if num !=4:
    a=float(input("Insira o valor do número a ser convertido:"))
if num == 4:
    a=str(input("Insira o valor do número a ser convertido:"))



def decimal():
    global a
    aux1 = 0
    if num == 2:
        aux2 = 2
    elif num ==3:
        aux2 = 8
    elif num==4:
        aux2=16
    try:
        aux3 = 9
        b=a
        resultado2 = 0
        while a>aux3:
            aux3 = aux3*10 + 9
        while aux3 >= 9:
            resto = b%10
            b = int(format(b/10, '.0f'))
            resultado = (aux2**aux1*resto)
            aux1+=1
            resultado2 = resultado2+resultado
            aux3 = (aux3-9)/10
    except:
        b = a.upper()[::-1] ##inverte e volta tudo em letra maiuscula, serve pra casos em que o numero for menor que 16 mas maior que 10
        for caractere in b: ##conta pra cada algarismo em b, eu substituiria o binario e octal pelo mesmo agora que o descobri, mas seria esforço jogado no lixo, minha logica foi bonitinha
            if caractere in string.ascii_letters:
                resultado = (ord(caractere) - 55) * (aux2 ** aux1)
            else:
                resultado = int(caractere) * (aux2**aux1)
            resultado2 = resultado + resultado2
            aux1+=1
    a = int(resultado2)
        
def revDec():
    global a
    resultado = 0
    resultado2=""
    b=a
    if num2 == 2:
        aux2 = 2
    elif num2 ==3:
        aux2 = 8
    elif num2==4:
        aux2=16
    if num2 !=4:
        while b>=aux2:
            resultado = int( b % aux2)
            resultado2 = resultado2+str(resultado)
            resultado3 = "".join(resultado2) #pra nao transformar em vetor de string, se nao buga com virgula
            b = int(format(b//aux2, '.0f'))
        
    if num2 == 4:
        while b>=aux2:
            resultado = b%aux2
            if resultado >=10:
                resultado =chr(resultado+55)
            elif int(resultado) < 10:
                resultado=int(resultado)
            resultado2 = resultado2+str(resultado)
            resultado3 = "".join(resultado2)
            b = int(format(b//aux2, '.0f'))
    if a<aux2 and num2!=4:
        a=int(b)
        return
    elif a<aux2 and num2==4:
        if b>=10:
            b = chr(int(b+55))
        a=str(b)
        return
    else:
        resultado2 = str(resultado3)+str(b)
        resultado2 = (resultado2[::-1])
        a = resultado2
##//////////////////////////////////////////////////##
if num == 1:
    revDec()
elif num2 == 1:
    decimal()
elif num == 2 or 3 or 4:
    decimal()
    revDec()
print("***Valor convertido: "+str(a))
print("     ////////////////////////////////")