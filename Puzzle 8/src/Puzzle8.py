import heapq
import time
from collections import deque

# gera os estados a partir do estado atual
def mover(estado):
    movimentos = ['cima', 'baixo', 'esquerda', 'direita']
    lista = []
    for movimento in movimentos:
        novo = estado[:]
        pos = novo.index(0)
        linha = pos // 3
        coluna = pos % 3
        if movimento == 'cima' and linha > 0:
            destino = pos - 3
        elif movimento == 'baixo' and linha < 2:
            destino = pos + 3
        elif movimento == 'esquerda' and coluna > 0:
            destino = pos - 1
        elif movimento == 'direita' and coluna < 2:
            destino = pos + 1
        else:
            continue
        novo[pos], novo[destino] = novo[destino], novo[pos]
        lista.append((novo, movimento))
    return lista

# heurística de Manhattan
def heuristica(estado, objetivo):
    distancia = 0
    for i in range(9):
        valor = estado[i]
        if valor != 0:
            # calcula a distância entre o estado atual e o estado objetivo
            objetivo_index = objetivo.index(valor)
            x1 = i // 3
            y1 = i % 3
            x2 = objetivo_index // 3
            y2 = objetivo_index % 3
            distancia += abs(x1 - x2) + abs(y1 - y2)
    return distancia

# heurística Hamming (peças fora do lugar)
def heuristica_h(estado, objetivo):
    return sum(1 for i in range(9) if estado[i] != 0 and estado[i] != objetivo[i])

# busca em largura
def busca_largura(estado_inicial, objetivo):
    inicio = time.time()
    fila = deque([(estado_inicial, [])])
    visitados = set()
    nos_visitados = 0

    while fila:  # fila não está vazia
        estado, caminho = fila.popleft()
        if tuple(estado) in visitados:
            continue
        visitados.add(tuple(estado))
        nos_visitados += 1

        if estado == objetivo:  # encontrou o estado objetivo
            fim = time.time()
            return caminho, nos_visitados, fim - inicio

        for prox, acao in mover(estado):  # gera os estados a partir do estado atual
            if tuple(prox) not in visitados:  # verifica se o estado já foi visitado
                fila.append((prox, caminho + [acao]))
    fim = time.time()
    return None, nos_visitados, fim - inicio

# busca em profundidade
def busca_profundidade(estado_inicial, objetivo, limite=100):
    inicio = time.time()
    pilha = [(estado_inicial, [])]
    visitados = set()
    nos_visitados = 0

    while pilha:
        estado, caminho = pilha.pop()
        if tuple(estado) in visitados:
            continue
        visitados.add(tuple(estado))
        nos_visitados += 1

        if estado == objetivo:
            fim = time.time()
            return caminho, nos_visitados, fim - inicio

        if len(caminho) < limite:
            for prox, acao in reversed(mover(estado)):
                if tuple(prox) not in visitados:
                    pilha.append((prox, caminho + [acao]))
    fim = time.time()
    return None, nos_visitados, fim - inicio

# busca A*
def busca_a_estrela(estado_inicial, objetivo, heuristica_func):
    fila = []
    heapq.heappush(fila, (heuristica_func(estado_inicial, objetivo), 0, estado_inicial, []))
    visitados = set()
    nos_visitados = 0  # contador de nós

    while fila:
        f, g, estado, caminho = heapq.heappop(fila)

        if tuple(estado) in visitados:
            continue
        visitados.add(tuple(estado))
        nos_visitados += 1

        if estado == objetivo:
            return caminho, nos_visitados

        for prox, acao in mover(estado):
            if tuple(prox) not in visitados:
                novo_caminho = caminho + [acao]
                novo_g = g + 1
                novo_f = novo_g + heuristica_func(prox, objetivo)
                heapq.heappush(fila, (novo_f, novo_g, prox, novo_caminho))
    return None, nos_visitados

def main():
    estado_inicial = [8, 6, 7, 2, 5, 4, 3, 0, 1] 
    estado_objetivo = [1,2,3,4,5,6,7,8,0]

    #facil 1, 2, 3, 4, 5, 6, 7, 0, 8
    #medio 1, 2, 3, 5, 0, 6, 4, 7, 8
    #dificil 8, 6, 7, 2, 5, 4, 3, 0, 1
    print("Escolha o método de busca:")
    print("1 - Busca em Largura (BFS)")
    print("2 - Busca em Profundidade (DFS)")
    print("3 - Busca A* com heurística de Manhattan")
    print("4 - Busca A* com heurística peças fora do lugar")
    escolha = input("Digite o número da opção: ")

    inicio = time.time()

    if escolha == "1":
        resultado = busca_largura(estado_inicial, estado_objetivo)
        fim = time.time()
        print("Solução encontrada:")
        print(resultado)
        print("Passos:", len(resultado))
        print("Tempo de execução:", fim - inicio)

    elif escolha == "2":
        resultado = busca_profundidade(estado_inicial, estado_objetivo)
        fim = time.time()
        print("Solução encontrada:")
        print(resultado)
        print("Passos:", len(resultado))
        print("Tempo de execução:", fim - inicio)

    elif escolha == "3":
        resultado, nos = busca_a_estrela(estado_inicial, estado_objetivo, heuristica)
        fim = time.time()
        print("Solução encontrada:")
        print(resultado)
        print("Passos:", len(resultado))
        print("Nós visitados:", nos)
        print("Tempo de execução:", fim - inicio)

    elif escolha == "4":
        resultado, nos = busca_a_estrela(estado_inicial, estado_objetivo, heuristica_h)
        fim = time.time()
        print("Solução encontrada:")
        print(resultado)
        print("Passos:", len(resultado))
        print("Nós visitados:", nos)
        print("Tempo de execução:", fim - inicio)

    else:
        print("Opção inválida.")
if __name__ == "__main__":
    main()