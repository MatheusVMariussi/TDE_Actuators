# Análise de Redes Complexas: Um projeto de Grafos

![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)
![Pandas](https://img.shields.io/badge/Pandas-2.0%2B-green.svg)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7%2B-purple.svg)

Este projeto realiza uma análise de redes complexas sobre um dataset de filmes e séries disponíveis em plataformas de streaming (Netflix, Amazon Prime e Disney+). O objetivo é modelar e analisar as relações de colaboração entre atores e diretores, identificando os atores e diretores mais centrais e influentes na indústria.

## Funcionalidades Principais

-   **Construção de Grafos:** Criação de um grafo direcionado (diretores -> atores) e um grafo não-direcionado (colaborações entre atores) a partir do dataset.
-   **Métricas de Centralidade:**
    -   **Centralidade de Grau (Degree Centrality):** Calcula o número de conexões diretas de cada nó (ator/diretor).
    -   **Centralidade de Proximidade (Closeness Centrality):** Mede a "distância" média de um nó a todos os outros nós da rede.
    -   **Centralidade de Intermediação (Betweenness Centrality):** Identifica os nós que atuam como "pontes" no fluxo de informação da rede.
-   **Análise Estrutural:**
    -   Cálculo do coeficiente de clustering para medir a tendência dos nós de se agruparem.
    -   Identificação do maior componente conectado do grafo.
    -   Plot da distribuição de graus para entender a topologia da rede.
-   **Algoritmos de Busca:** Implementação dos algoritmos de Busca em Largura (BFS) e Busca em Profundidade (DFS).
-   **Exportação de Dados:** Os grafos e os resultados das análises de centralidade são salvos em arquivos `.txt` para fácil acesso e verificação.

## Estrutura do Projeto

O código é organizado da seguinte forma:

```

.
├── main.py             \# Script principal que executa a análise completa
├── graph.py            \# Classe `Graph` que encapsula a lógica de criação e análise dos grafos
├── utils/
│   └── search.py       \# Módulo com as implementações dos algoritmos de busca (BFS e DFS)
│
├── data/
│   ├── netflix\_amazon\_disney\_titles.csv  \# Dataset original
│   ├── direct\_graph.txt                  \# Grafo direcionado (arestas)
│   ├── undirected\_graph.txt              \# Grafo não-direcionado (arestas)
│   ├── centralidade\_grau\_atores.txt      \# Resultados da centralidade de grau
│   └── ...                               \# Outros arquivos de resultados
│
├── d\_graph\_degree\_dist.png   \# Imagem da distribuição de graus (grafo direcionado)
├── u\_graph\_degree\_dist.png   \# Imagem da distribuição de graus (grafo não-direcionado)
└── requirements.txt        \# Dependências do projeto

````

### 1. Executar a Análise

O script principal automatiza todo o processo: carrega o dataset, constrói os grafos, executa as análises e salva os resultados.

```bash
python main.py
```

## Análise e Resultados

Após a execução, os seguintes artefatos são gerados e salvos no diretório `data/`:

  - **Arquivos de Grafo (`.txt`):** Listas de arestas para os grafos direcionado e não-direcionado, permitindo a reconstrução da rede em outras ferramentas.
  - **Relatórios de Centralidade (`.txt`):** Rankings dos 20 atores e diretores mais centrais para cada métrica calculada.
  - **Log de Execução (`execution_log.txt`):** Um registro detalhado de cada etapa da análise, incluindo o número de nós, arestas, coeficiente de clustering e o tamanho do maior componente conectado.

Adicionalmente, os gráficos da distribuição de graus são salvos na raiz do diretório, mostrando visualmente a estrutura da rede.

## Dependências

  - `pandas`: Para manipulação e leitura do dataset.
  - `networkx`: Para a criação, manipulação e análise dos grafos.
  - `matplotlib` e `seaborn`: Para a visualização dos dados, como a distribuição de graus.

Este projeto oferece uma base sólida para estudos mais aprofundados sobre redes de colaboração na indústria do entretenimento, permitindo a extração de insights valiosos sobre sua estrutura e dinâmica.
