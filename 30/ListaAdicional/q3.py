def ler_corrida(nome_arquivo):
    with open(nome_arquivo, 'r') as f:
        linhas = [l.strip() for l in f if l.strip() != ''] #se a linha nao for vazia, bota em linhas
    #cada linha é algo, da terceira em diante é os piloto
    circuito = linhas[0]
    distancia = float(linhas[1])
    voltas = int(linhas[2])
    pilotos = linhas[3:]

    return circuito, distancia, voltas, pilotos


def ler_tempos(piloto): 
    nome = piloto.replace(' ', '_') + '.txt' #ayrton senna -> ayrton_senna
    with open(nome, 'r') as f:
        return [float(l) for l in f if l.strip() != ''] #se a linha nao for vazia, retorna os floats dos tempos


def hhmmss(seg): #transforma o tempo de segundo pra hora/minuto/segundo
    seg = int(seg)
    return f'{seg // 3600:02d}:{(seg % 3600) // 60:02d}:{seg % 60:02d}' #02d faz virar um inteiro de 2 digito, 2 -> 02
def mmss(seg):
    seg = int(seg)
    return f'{seg // 60:02d}:{seg % 60:02d}'


def velocidade(distancia_km, tempo_seg):
    return distancia_km / (tempo_seg / 3600)


def analisar_piloto(piloto, distancia, voltas): #usa algumas funcoes
    tempos = ler_tempos(piloto)
    completou = len(tempos) >= voltas
    tempo_total = sum(tempos)
    melhor_volta = min(tempos) #min = menor numero

    return {
        'nome': piloto,
        'completou': completou,
        'voltas_feitas': len(tempos),
        'tempo_total': tempo_total,
        'melhor_volta': melhor_volta,
        'vel_media': velocidade(distancia * len(tempos), tempo_total),
        'vel_melhor_volta': velocidade(distancia, melhor_volta)
    }


def classificar(pilotos):
    completaram = sorted([p for p in pilotos if p['completou']], key=lambda p: p['tempo_total']) #coisa nova aqui, key serve pra dizer o sorted qual o criterio de organizacao
    abandonaram = sorted([p for p in pilotos if not p['completou']], key=lambda p: p['tempo_total']) # aí o lambda é tipo o => do javascript, cria uma mini funcao na hora
    return completaram + abandonaram #quero voltar pro meu javascriptzinho


def gerar_relatorio(circuito, distancia, voltas, classificacao):
    nome_saida='resultado.txt'
    with open(nome_saida, 'w', encoding='utf-8') as f:
        f.write('RESULTADO DA CORRIDA\n\n')
        f.write(f'Circuito: {circuito}\n')
        f.write(f'Distância por volta: {distancia} km\n')
        f.write(f'Total de voltas: {voltas}\n\n')
        f.write('Classificação final:\n\n')

        for posicao, p in enumerate(classificacao, start=1): #olha que legal, mais uma coisa nova, enumerate serve pra pra retornar ambos o indice e oque ta escrito nesse indice
            #o start do coiso aqui de cima é em 1 pq é classificacao, começar em primeiro lugar, ele vai passar pela galera q foi organizada no classificar()
            f.write(f'{posicao}º - {p["nome"]}\n') 

            if p['completou']:
                f.write('Situação: Concluiu\n')
            else:
                f.write('Situação: Abandonou\n')
                f.write(f'Voltas completadas: {p["voltas_feitas"]} de {voltas}\n')

            f.write(f'Tempo total: {hhmmss(p["tempo_total"])}\n')
            f.write(f'Velocidade média: {round(p["vel_media"], 2)} km/h\n')
            f.write(f'Melhor volta: {mmss(p["melhor_volta"])}\n')
            f.write(f'Velocidade média da melhor volta: {round(p["vel_melhor_volta"], 2)} km/h\n\n')

        mais_rapido = min(classificacao, key=lambda p: p['melhor_volta'])
        f.write('Volta mais rápida da corrida:\n')
        f.write(f'Piloto: {mais_rapido["nome"]}\n')
        f.write(f'Tempo: {mmss(mais_rapido["melhor_volta"])}\n')


def main():
    circuito, distancia, voltas, pilotos = ler_corrida('corrida.txt')
    dados = [analisar_piloto(p, distancia, voltas) for p in pilotos]
    classificacao = classificar(dados)
    gerar_relatorio(circuito, distancia, voltas, classificacao)
    print('Relatório gerado em resultado.txt')


main()