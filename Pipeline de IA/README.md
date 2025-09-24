# Projeto da Lista 11 - Inteligência Artificial

Este projeto foi desenvolvido para a disciplina de Inteligência Artificial e foca na análise de dados do famoso dataset do Titanic. O objetivo é aplicar diferentes técnicas de Machine Learning para prever a sobrevivência dos passageiros e identificar padrões nos dados.

## 📝 Descrição do Projeto

O trabalho aborda um pipeline completo de IA, incluindo:
- Pré-processamento e limpeza dos dados.
- Engenharia de features para criar novas variáveis relevantes.
- Aplicação de algoritmos de classificação (Machine Learning Supervisionado).
- Uso de algoritmos de clusterização (Machine Learning Não Supervisionado) para encontrar grupos de passageiros.

## 📂 Estrutura de Arquivos

O repositório está organizado da seguinte forma:

- **/dados:** Contém os datasets utilizados (`train.csv`, `test.csv`, `gender_submission.csv`).
- **/notebooks:** Contém os notebooks com todo o código desenvolvido.
  - `LendoTratandoArq.ipynb`: Notebook responsável pela leitura, tratamento e pré-processamento dos dados.
  - `DecisionTree.ipynb`: Implementação e avaliação do modelo de Árvore de Decisão.
  - `Random_Forest.ipynb`: Implementação e avaliação do modelo Random Forest.
  - `Kmeans.ipynb`: Aplicação do algoritmo de clusterização K-Means.
- **/relatorio:** Contém o relatório final do projeto em PDF (`Lista11IA.pdf`) com a análise detalhada dos resultados.

## 🤖 Modelos Utilizados

Foram explorados os seguintes algoritmos:

1.  **Árvore de Decisão:** Um modelo supervisionado para prever a sobrevivência.
2.  **Random Forest:** Um ensemble de árvores de decisão para melhorar a precisão da previsão.
3.  **K-Means:** Um algoritmo não supervisionado para agrupar passageiros em clusters com características semelhantes.

## 📊 Resultados

O relatório completo com a análise dos resultados, métricas de avaliação e conclusões pode ser encontrado em `/relatorio/Lista11IA.pdf`. O modelo de Árvore de Decisão obteve o melhor desempenho, com uma acurácia de 82%.

---
