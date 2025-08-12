# TDE5

Análise de Redes Complexas

Neste trabalho, você e sua equipe, irão explorar os relacionamentos entre criadores de conteúdo
disponível nas principais plataformas de streaming (Netflix, Amazon Prime Video e Disney+). A partir de
um conjunto de dados1 com informações sobre 19.621 filmes e séries envolvendo 61.811 atores/atrizes
e 10.870 diretores, você deverá construir dois grafos para a condução de análises exploratórias:
1. Um grafo ponderado direcionado que representa as relações entre os atores/atrizes com os
diretores das obras, considerando todos os filmes e séries do catálogo;
2. Um grafo ponderado não-direcionado que representa as relações entre os atores/atrizes em uma
obra, considerando todos os filmes e séries do catálogo.
Para ilustrar, considere a entrada abaixo do conjunto de dados com informações da série Breaking Bad.
As informações sobre o(s) diretor(es) e atores/atrizes são apresentadas nas colunas director e cast.
Na construção do primeiro grafo (direcionado), é necessário estabelecer conexões ponderadas de acordo
com a quantidade de colaborações partindo de cada ator/atriz até o nome de cada diretor. Na figura
abaixo, o processo é ilustrado considerando os 10 atores e 1 dos diretores. No entanto, o processo deve
ser realizado para cada um dos diretores listados (Michelle MacLaren, Adam Bernstein, etc).
Na construção do segundo grafo (não-direcionado), é necessário estabelecer conexões ponderadas entre
todos os atores/atrizes que participaram de um mesmo filme/série, conforme ilustrado a seguir. Em
ambos os grafos, o peso das conexões é equivalente a quantidade de colaborações em diferentes obras.
Por simplicidade, o grafo abaixo não contém pesos, mas você deve considerá-los.
