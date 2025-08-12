import pandas as pd
from unidecode import unidecode
from graph import DirectedGraph, UndirectedGraph
import time
from datetime import datetime

def normalize_name(name):
    name = name.upper()
    name = unidecode(name) # Remove acentos (ex: "Sônia" -> "Sonia")
    name = name.strip()
    return name

def build_directed_graph(df, actors, directors):
    D_Graph = DirectedGraph()
    
    for director in directors:
        D_Graph.add_node(director)
    
    for actor in actors:
        D_Graph.add_node(actor)
    
    for _, row in df.iterrows():
        if pd.notna(row['director']) and pd.notna(row['cast']):
            directors_films = [normalize_name(d) for d in row['director'].split(',')]
            actors_films = [normalize_name(a) for a in row['cast'].split(',')]
            
            for actor in actors_films:
                for director in directors_films:
                    D_Graph.add_edge(actor, director, 1)
    
    D_Graph.print_adjacency_list()

    return D_Graph

def build_undirected_graph(df, actors):
    U_Graph = UndirectedGraph()
    
    for actor in actors:
        U_Graph.add_node(actor)
    
    for _, row in df.iterrows():
        if pd.notna(row['cast']):
            actors_films = [normalize_name(a) for a in row['cast'].split(',')]
            
            for i in range(len(actors_films)):
                for j in range(i + 1, len(actors_films)):
                    U_Graph.add_edge(actors_films[i], actors_films[j], 1)
    
    U_Graph.print_adjacency_list()

    return U_Graph

def main():
    start_time = time.time()

    df = pd.read_csv('data/netflix_amazon_disney_titles.csv')
    
    actors = set()
    directors = set()
    
    for _, row in df.iterrows():
        if pd.notna(row['director']):
            directors.update([normalize_name(d) for d in row['director'].split(',')])
        
        if pd.notna(row['cast']):
            actors.update([normalize_name(a) for a in row['cast'].split(',')])
    
    # Construindo os grafos direcionado e não direcionado
    D_Graph = build_directed_graph(df, actors, directors)
    U_Graph = build_undirected_graph(df, actors)

    print(D_Graph)    
    print(U_Graph)
    print()

    print(f"[DIRECIONADO]:     Distribuição de Graus:")
    D_Graph.plot_degree_distribution()
    print(f"[NÃO DIRECIONADO]: Distribuição de Graus:")
    U_Graph.plot_degree_distribution()
    print()

    print(f"[DIRECIONADO]:     Número de componentes fortemente conexos: {D_Graph.components_count()}")
    print(f"[NÃO DIRECIONADO]: Número de componentes conexos:            {U_Graph.components_count()}")
    print()

    print(f"[DIRECIONADO]:     10 diretores mais influentes (Centralidade de Grau):")
    most_influential_directors = D_Graph.get_top_k_by_in_degree_centrality(10)
    for idx, (director, centrality) in enumerate(most_influential_directors, 1):
        print(f"                       {idx}. {director}: {centrality:.4f}")
    print(f"[NÃO DIRECIONADO]: 10 atores/atrizes mais influentes (Centralidade de Grau):")
    most_inluential_actors = U_Graph.get_top_k_by_degree_centrality(10)
    for idx, (actor, centrality) in enumerate(most_inluential_actors, 1):
        print(f"                       {idx}. {actor}: {centrality:.4f}")
    print()

    print(f"[DIRECIONADO]:     10 diretores mais influentes (Centralidade de Proximidade):")
    most_influential_directors_closeness = D_Graph.get_top_k_by_closeness_centrality(10, 
        save_to_file='data/centralidade_proximidade_diretores.txt')
    for idx, (director, centrality) in enumerate(most_influential_directors_closeness, 1):
        print(f"                       {idx}. {director}: {centrality:.4f}")
    print()
    print(f"[NÃO DIRECIONADO]: 10 atores/atrizes mais influentes (Centralidade de Proximidade):")
    most_inluential_actors_closeness = U_Graph.get_top_k_by_closeness_centrality(10, 
        save_to_file='data/centralidade_proximidade_atores.txt')
    for idx, (actor, centrality) in enumerate(most_inluential_actors_closeness, 1):
        print(f"                       {idx}. {actor}: {centrality:.4f}")
    print()

    print(f"[DIRECIONADO]:     10 diretores mais influentes (Centralidade de Intermediação):      --NÃO IMPLEMENTADO--")
    print(f"[NÃO DIRECIONADO]: 10 atores/atrizes mais influentes (Centralidade de Intermediação): --NÃO IMPLEMENTADO--")
    print()

    end_time = time.time()
    total_time = end_time - start_time

    # Formata o tempo para minutos e segundos para melhor leitura
    minutes = int(total_time // 60)
    seconds = total_time % 60
    
    # Imprime o tempo formatado no console
    time_string = f"Tempo total de execução: {minutes} minuto(s) e {seconds:.2f} segundos."
    print("="*50)
    print(time_string)
    print("="*50)

if __name__ == "__main__":
    main()
