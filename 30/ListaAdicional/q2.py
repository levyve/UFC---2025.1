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


def validar_movimento(i, j): #ve se o indice ta dentro do tabuleiro
    return 0 <= i < 8 and 0 <= j < 8


def analisar_peca(matriz, i, j, peca): #vai analisar os movimentos de uma peça, recebe o tabuleiro, indices da peca e "cor" dela
    movimentos = []
    capturas = []
    direcao = 1 if peca == 1 else -1 #se a peca for 1 ela vai pra cima, se nao ele vai pra baixo
    adversaria = 2 if peca == 1 else 1 # se a peca for 1, o inimigo dela é 2 e vice versa

    for dj in (-1, 1): #se as casas na diagonais estao livres e dentro do tabuleiro, é um movimento possivel
        ni, nj = i + direcao, j + dj #vai dizer se a peça vai pra cima ou pra baixo(direcao), aí depois vai ver se pode ir pra esquerda e direita
        if validar_movimento(ni, nj) and matriz[ni][nj] == 0: 
            movimentos.append(((i, j), (ni, nj))) #guarda onde ta e onde pode ir

        pi, pj = i + 2 * direcao, j + 2 * dj #a casa logo depois do pulo caso tenha uma peça pra capturar
        if (validar_movimento(ni, nj) and validar_movimento(pi, pj)
                and matriz[ni][nj] == adversaria and matriz[pi][pj] == 0):
            capturas.append(((i, j), (ni, nj), (pi, pj)))

    return movimentos, capturas


def analisar_cor(matriz, peca): #recebe o tabuleiro e cor das pecas, retorna um dicionario com a analise da cor
    quantidade = 0
    movimentos = []
    capturas = []
    sem_movimento = []

    for i in range(8):
        for j in range(8):
            if matriz[i][j] != peca:
                continue #pula a peca se nao for da cor que a gente quer(Racismo)
            quantidade += 1
            movs, caps = analisar_peca(matriz, i, j, peca)
            movimentos += movs
            capturas += caps #CAPS
            if not movs and not caps:
                sem_movimento.append((i, j)) #o indice de quem ta sem oque fazer

    return { #dicionario
        'quantidade': quantidade,
        'movimentos': movimentos,
        'capturas': capturas,
        'sem_movimento': sem_movimento
    }


def analisar_tabuleiro(nome_arquivo): #analisa o tabuleiro, ve o numero de pecas e se o arquivo é valido
    matriz = ler_arquivo(nome_arquivo)

    estrutura_ok = (
        matriz is not None and len(matriz) == 8 and #matriz existe, tem 8 linha
        all(len(linha) == 8 and all(v in (0, 1, 2) for v in linha) for linha in matriz) #8 colunas, cada valor é 0, 1 ou 2
    )
    if not estrutura_ok:
        return {'arquivo_valido': False}

    return {
        'arquivo_valido': True,
        'brancas': analisar_cor(matriz, 1),
        'pretas': analisar_cor(matriz, 2)
    }


def gerar_relatorio(resultado): #gera o relatorio da situacao
    nome_saida='relatorio_damas.txt'
    with open(nome_saida, 'w', encoding='utf-8') as f:
        f.write('=' * 60 + '\n')
        f.write('RELATÓRIO DO JOGO DE DAMAS\n')
        f.write('=' * 60 + '\n\n')

        if not resultado['arquivo_valido']:
            f.write('Arquivo inválido!\n')
            return

        for peca in ('brancas', 'pretas'): #um laco que testa com branca e com preta
            dados = resultado[peca] #vai puxar do dicionario
            # daqui pra baixo é só puxando dados
            f.write(f'Peças {peca}: {dados["quantidade"]}\n\n')

            f.write(f'Movimentos simples das {peca}:\n')
            for origem, destino in dados['movimentos']:
                f.write(f'{origem} -> {destino}\n')
            if not dados['movimentos']:
                f.write('Nenhum\n')
            f.write('\n')

            f.write(f'Capturas das {peca}:\n')
            for origem, capturada, destino in dados['capturas']:
                f.write(f'{origem} captura {capturada} e vai para {destino}\n')
            if not dados['capturas']:
                f.write('Nenhuma\n')
            f.write('\n')

            f.write(f'Peças {peca} sem movimento:\n')
            f.write(' '.join(str(p) for p in dados['sem_movimento']) if dados['sem_movimento'] else 'Nenhuma')
            f.write('\n\n')

        f.write('=' * 60 + '\n')


def main():
    nome_arquivo = input('Digite o nome do arquivo com o tabuleiro: ')
    resultado = analisar_tabuleiro(nome_arquivo)
    gerar_relatorio(resultado)

    if not resultado['arquivo_valido']:
        print('Arquivo inválido!')
        return

    print(f'Peças brancas: {resultado["brancas"]["quantidade"]}')
    print(f'Peças pretas: {resultado["pretas"]["quantidade"]}')
    print('Relatório salvo em relatorio_damas.txt')


main()