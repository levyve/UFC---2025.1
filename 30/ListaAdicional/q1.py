def ler_arquivo(nome_arquivo):
    try:
        with open(nome_arquivo, 'r') as f:
            matriz = []
            for linha in f:
                #transforma a linha em lista, transforma cada elemento em inteiro, taca numa outra lista, taca na matriz.
                    linha_convertida = []
                    for v in linha.split():
                        numero = int(v)
                        linha_convertida.append(numero)
                    matriz.append(linha_convertida)
        return matriz
    except (FileNotFoundError):
        print("Nome do arquivo errado, voce colocou '.txt' quando o programa pediu?")
    except (ValueError):
        print("Há valores que nao sao numeros no arquivo")


def bloco(matriz, i, j): #dado uma certa posicao no sudoku, retorna o bloco dela
    bi, bj = (i // 3) * 3, (j // 3) * 3 #vai retornar 0, 3 ou 6
    bloco = []
    for li in range(bi, bi + 3): #vai de bi até bi+3
        for cj in range(bj, bj + 3):
            elemento = matriz[li][cj]
            bloco.append(elemento)
    return bloco


def tem_repeticao(grupo): #Verifica se há repeticao na linha, coluna, ou grupo
    valores = [v for v in grupo if v != 0] #valores é cada valor em grupo que não é zero
    if len(valores) != len(set(valores)):
        return True
    else:
        return False


def validar_sudoku(nome_arquivo): #ve se ta de acordo com as regras
    matriz = ler_arquivo(nome_arquivo)
    validar_estrutura = True

    for linha in matriz: #verifica se tem 9 linhas, 9 colunas, numeros de 0-9
        if len(linha) != 9:
            validar_estrutura= False
        for v in linha:
            if v<0 or v>9:
                validar_estrutura = False     
    if matriz is not None and len(matriz) == 9 and validar_estrutura:
        estrutura_ok = True
    else:
        estrutura_ok = False
    
    if not estrutura_ok:
        return {'arquivo_valido': False}
    #all é um código que verifica se tudo dentro dele é verdadeiro, espera uma lista bool
    linhas_ok = all(not tem_repeticao(matriz[i]) for i in range(9)) #laço FOR reduzido, verificada cada linha da matriz se tem repeticao
    colunas_ok = all(not tem_repeticao([matriz[i][j] for i in range(9)]) for j in range(9)) #Exata mesma coisa só que pra coluna,com i aumentando primeiro que j
    blocos_ok = all(not tem_repeticao(bloco(matriz, i, j)) for i in range(0, 9, 3) for j in range(0, 9, 3)) #chama a funcao que transforma matriz em bloco e faz a mesma coisa
    regras_ok = linhas_ok and colunas_ok and blocos_ok 

    vazias = [(i, j) for i in range(9) for j in range(9) if matriz[i][j] == 0] #retorna os indices de onde tem 0
    possibilidades = {}
    for i, j in vazias: #pra cada dupla
        candidatos = set(range(1, 10)) - set(matriz[i]) - {matriz[x][j] for x in range(9)} - set(bloco(matriz, i, j)) #de 1-9, tira os repetidos da linha, coluna e bloco
        possibilidades[(i, j)] = candidatos #pra chave ij, há candidatos como possiveis numeros


    completo = len(vazias) == 0

    if completo and regras_ok:
        status = 'Sudoku completo e correto'
    elif regras_ok:
        status = 'Sudoku incompleto, mas válido'
    else:
        status = 'Sudoku inválido'

    return { #pro relatorio
        'arquivo_valido': True,
        'linhas_validas': linhas_ok,
        'colunas_validas': colunas_ok,
        'blocos_validos': blocos_ok,
        'estrutura_valida': regras_ok,
        'completo': completo,
        'vazias': vazias,
        'possibilidades': possibilidades,
        'status': status
    }


def gerar_relatorio(r): #cria o relatorio, recebe um dicionario com todas as validacoes
    nome_saida='relatorio_sudoku.txt'
    with open(nome_saida, 'w', encoding='utf-8') as f:
        f.write('=' * 60 + '\n')
        f.write('RELATÓRIO DE VALIDAÇÃO E ANÁLISE DE SUDOKU\n')
        f.write('=' * 60 + '\n\n')

        if not r['arquivo_valido']:
            f.write('Arquivo válido: NÃO\n')
            return

        f.write('Arquivo válido: SIM\n\n')
        f.write(f'Linhas válidas: {"SIM" if r["linhas_validas"] else "NÃO"}\n') #acessa o dicionario do validar sudoku e ve cada coisa
        f.write(f'Colunas válidas: {"SIM" if r["colunas_validas"] else "NÃO"}\n')
        f.write(f'Blocos 3×3 válidos: {"SIM" if r["blocos_validos"] else "NÃO"}\n\n')

        f.write(f'Sudoku completo: {"SIM" if r["completo"] else "NÃO"}\n')
        f.write(f'Sudoku válido até o momento: {"SIM" if r["estrutura_valida"] else "NÃO"}\n\n')

        if r['vazias']:
            f.write('Células vazias:\n')
            f.write(' '.join(f'({i}, {j})' for i, j in r['vazias']) + '\n\n') #pra cada dupla(indice da matriz) nas vazias, printa elas com um espaço, aí quebra linha

            f.write('Possibilidades:\n')
            for i, j in sorted(r['vazias']): #acessa os indices de vazia, e ve quais as possibilidades dele em possibilidades, aí organiza em forma crescente
                poss = ', '.join(str(v) for v in sorted(r['possibilidades'][(i, j)])) #str(v) é pra poder agrupar os numeros como string, se nao dá erro :O. Separacao por virgula
                f.write(f'({i}, {j}): {{{poss}}}\n')
            f.write('\n')

        f.write(f'Resultado final: {r["status"]}\n')
        f.write('=' * 60 + '\n')


def main(): #usa as funcoes, chama tudo e organiza
    nome_arquivo = input('Digite o nome do arquivo com o Sudoku: ')
    resultado = validar_sudoku(nome_arquivo)
    gerar_relatorio(resultado)

    if not resultado['arquivo_valido']:
        print('Arquivo inválido!')
        return

    print(f'Sudoku completo: {"SIM" if resultado["completo"] else "NÃO"}')
    print(f'Sudoku válido até o momento: {"SIM" if resultado["estrutura_valida"] else "NÃO"}')
    print(f'Status: {resultado["status"]}')
    print('Relatório salvo em relatorio_sudoku.txt')



main()