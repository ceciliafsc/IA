# Projeto da Lista 9 - Inteligência Artificial: Solucionador do 8-Puzzle

Este projeto implementa e compara diferentes algoritmos de busca para resolver o clássico quebra-cabeça Puzzle-8. O objetivo é encontrar o caminho mais eficiente do estado inicial até a solução.

## 📝 Descrição do Projeto

O código em Python (`Puzzle8.py`) implementa um solucionador para o Puzzle-8 utilizando três abordagens distintas de busca:

1.  **Busca em Largura (BFS):** Um algoritmo de busca cega que garante encontrar a solução com o menor número de movimentos.
2.  **Busca em Profundidade (DFS):** Outro algoritmo de busca cega, que explora um ramo da árvore de busca o mais fundo possível antes de retroceder.
3.  **Busca A* (A-Estrela):** Um algoritmo de busca informada (heurística) que combina o custo do caminho percorrido com uma estimativa do custo restante. Foram implementadas duas heurísticas:
    * **Distância de Manhattan:** Soma das distâncias verticais e horizontais de cada peça até sua posição correta.
    * **Peças Fora do Lugar (Hamming):** Contagem de quantas peças não estão em sua posição final.

## 📂 Estrutura de Arquivos

-   **/src:** Contém o código-fonte da implementação em Python (`Puzzle8.py`).
-   **/bin:** Contém uma versão executável do programa para Windows (`puzzle8.exe`).
-   **/relatorio:** Contém o relatório final do projeto (`Lista_9_IA.pdf`), com a análise de desempenho e a comparação detalhada dos algoritmos.

## 📊 Resultados

A análise comparativa e os resultados de desempenho de cada algoritmo (tempo de execução, número de nós visitados e tamanho do caminho) estão documentados em detalhes no arquivo `/relatorio/Lista_9_IA.pdf`. A busca A* com a heurística de Manhattan demonstrou ser a mais eficiente para resolver os estados mais difíceis do problema.
