from abc import ABC, abstractmethod
import matplotlib.pyplot as plt
import numpy as np
from collections import defaultdict
from utils.search import Stack, Tarjan
from concurrent.futures import ProcessPoolExecutor # Importado para paralelização
import os # Importado para controlar o número de workers

# --- Início da Seção de Otimização ---

# Variáveis globais que existirão em cada processo trabalhador.
# Elas serão None no processo principal, mas preenchidas nos workers.
WORKER_ADJ_LIST = None
WORKER_ORDER = 0

def init_worker(adj_list, order):
    """
    Função inicializadora para cada processo trabalhador.
    Recebe os dados do grafo e os armazena em variáveis globais
    para evitar a serialização repetida.
    """
    global WORKER_ADJ_LIST, WORKER_ORDER
    WORKER_ADJ_LIST = adj_list
    WORKER_ORDER = order

def _calculate_closeness_worker(u):
    """
    Função que executa em cada trabalhador.
    Ela só recebe o nó 'u' e usa os dados do grafo
    armazenados nas variáveis globais do worker.
    """
    if WORKER_ORDER <= 1 or u not in WORKER_ADJ_LIST:
        return 0.0

    # Lógica do BFS para encontrar os caminhos mais curtos
    distances = {node: float('inf') for node in WORKER_ADJ_LIST}
    distances[u] = 0
    queue = [u]
    head = 0
    while head < len(queue):
        current_node = queue[head]
        head += 1
        for neighbor, _ in WORKER_ADJ_LIST[current_node]:
            if distances[neighbor] == float('inf'):
                distances[neighbor] = distances[current_node] + 1
                queue.append(neighbor)

    # Lógica do cálculo de centralidade de proximidade
    total_distances = 0
    nodes_reached = 0
    for node, dist in distances.items():
        if dist != float('inf') and node != u:
            total_distances += dist
            nodes_reached += 1
    
    if total_distances == 0 or nodes_reached == 0:
        return 0.0
    
    reachability_factor = nodes_reached / (WORKER_ORDER - 1)
    closeness = (nodes_reached / total_distances) * reachability_factor
    return closeness

# --- Fim da Seção de Otimização ---

class BaseGraph(ABC):
    def __init__(self):
        self.adjacency_list = defaultdict(list)
        self.order = 0
        self.size = 0

    def print_order(self):
        print(f"A ordem do grafo é {self.order}")

    def print_size(self):
        print(f"O tamanho do grafo é {self.size}")

    def add_node(self, u):
        if not u in self.adjacency_list:
            self.adjacency_list[u] = []
            self.order += 1

    @abstractmethod
    def add_edge(self, u, v, peso):
        pass

    @abstractmethod
    def remove_node(self, u):
        pass

    @abstractmethod
    def remove_edge(self, u, v):
        pass

    @abstractmethod
    def degree(self, u):
        pass

    @abstractmethod
    def update_weight(self, u, v, novo_peso):
        pass

    @abstractmethod
    def components_count(self):
        pass
    
    @abstractmethod
    def degree_centrality(self, u):
        pass

    @abstractmethod
    def closeness_centrality(self, u):
        pass

    def get_weight(self, u, v):
        if self.has_edge(u, v):
            for vizinho in self.adjacency_list[u]:
                if vizinho[0] == v:
                    return vizinho[1]
        return None

    def has_edge(self, u, v):
        if u in self.adjacency_list:
            for vizinho in self.adjacency_list[u]:
                if v == vizinho[0]:
                    return True
        return False

    def print_adjacency_list(self):
        filename = 'data/direct_graph.txt' if isinstance(self, DirectedGraph) else 'data/undirected_graph.txt'
        with open(filename, 'w', encoding="utf-8") as f:
            f.write("----Grafo----\n")
            for vertice, vizinhos in self.adjacency_list.items():
                text = f"{vertice}: "
                for vizinho in vizinhos:
                    text += f"{vizinho} -> "
                f.write(text + "\n")
            f.write("===============\n")

class DirectedGraph(BaseGraph):
    def __str__(self):
        return f"[DIRECIONADO]:     Nº de vértices: {self.order} | Nº de arestas: {self.size}"

    def add_edge(self, u, v, peso):
        self.add_node(u)
        self.add_node(v)

        if peso >= 0:
            if not self.has_edge(u, v):
                self.adjacency_list[u].append((v, peso))                
                self.size += 1
            else:
                self.update_weight(u, v, peso)
        else:
            print("Peso inferior a 0")

    def remove_node(self, u):
        if u in self.adjacency_list:
            self.size -= len(self.adjacency_list[u])
            del self.adjacency_list[u]

            for vertice in list(self.adjacency_list.keys()):
                for vizinho in self.adjacency_list[vertice][:]:
                    if vizinho[0] == u:
                        self.adjacency_list[vertice].remove(vizinho)
                        self.size -= 1
                
            self.order -= 1

    def remove_edge(self, u, v):
        if self.has_edge(u, v):
            for vizinho in self.adjacency_list[u][:]:
                if v == vizinho[0]:
                    self.adjacency_list[u].remove(vizinho)
                    self.size -= 1
                    return

    def indegree(self, u):
        total_grau_entrada = 0
        for vertice in self.adjacency_list.keys():
            if vertice != u and self.has_edge(vertice, u):
                total_grau_entrada += 1
        return total_grau_entrada

    def outdegree(self, u):
        return len(self.adjacency_list[u]) if u in self.adjacency_list else 0

    def degree(self, u):
        return self.indegree(u) + self.outdegree(u)

    def update_weight(self, u, v, novo_peso):
        if self.has_edge(u, v):
            for i, vizinho in enumerate(self.adjacency_list[u]):
                if vizinho[0] == v:
                    self.adjacency_list[u][i] = (v, novo_peso)
                    break

    def components_count(self):
        if self.order == 0:
            return 0
        tarjan = Tarjan(self)
        return tarjan.count_components()
    
    def degree_centrality(self, u):
        if self.order <= 1:
            return 0.0
        
        return self.degree(u) / (self.order - 1)
    
    def in_degree_centrality(self, u):
        if self.order <= 1:
            return 0.0
        
        return self.indegree(u) / (self.order - 1)
    
    def out_degree_centrality(self, u):
        if self.order <= 1:
            return 0.0
        
        return self.outdegree(u) / (self.order - 1)
    
    def get_top_k_by_in_degree_centrality(self, k=10):
      in_degrees = {u: 0 for u in self.adjacency_list}
      for u in self.adjacency_list:
          for v, _ in self.adjacency_list[u]:
              if v in in_degrees:
                  in_degrees[v] += 1 

      all_centralities = {
          u: degree / (self.order - 1) for u, degree in in_degrees.items()
      }

      sorted_vertices = sorted(all_centralities.items(), key=lambda item: item[1], reverse=True)

      return sorted_vertices[:k]

    def get_degree_distribution(self):
      distribution = defaultdict(int)

      in_degrees = {u: 0 for u in self.adjacency_list}
      for u in self.adjacency_list:
          for v, _ in self.adjacency_list[u]:
              if v in in_degrees:
                  in_degrees[v] += 1
      
      for u in self.adjacency_list:
          total_degree = in_degrees[u] + self.outdegree(u)
          distribution[total_degree] += 1
          
      return dict(sorted(distribution.items()))

    def plot_degree_distribution(self, filename='d_graph_degree_dist.png', title='Distribuição de Graus (Direcionado)'):
        distribution = self.get_degree_distribution()
        
        degrees = list(distribution.keys())
        counts = list(distribution.values())

        plt.figure(figsize=(14, 7))
        plt.bar(degrees, counts, log=True, color='purple')
        plt.title(title, fontsize=18)
        plt.xlabel('Grau', fontsize=14)
        plt.ylabel('Nº de Vértices', fontsize=14)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        plt.tight_layout()
        plt.savefig(filename)
        print(f"Gráfico da distribuição salvo como '{filename}'")
    
    def closeness_centrality(self, u):
        return _calculate_closeness_worker(u)
    
    def get_top_k_by_closeness_centrality(self, k=10, save_to_file=None):
        nodes = list(self.adjacency_list.keys())
        
        with ProcessPoolExecutor(max_workers=os.cpu_count(), initializer=init_worker, initargs=(self.adjacency_list, self.order)) as executor:
            centralities = executor.map(_calculate_closeness_worker, nodes)
            all_centralities = dict(zip(nodes, centralities))

        sorted_vertices = sorted(all_centralities.items(), key=lambda item: item[1], reverse=True)

        if save_to_file:
            print(f"Salvando todos os resultados de centralidade em '{save_to_file}'...")
            with open(save_to_file, 'w', encoding='utf-8') as f:
                f.write("Rank | Nome | Centralidade de Proximidade\n")
                f.write("-------------------------------------------\n")
                for rank, (node, centrality) in enumerate(sorted_vertices, 1):
                    # Usamos mais casas decimais para o arquivo de dados completo
                    f.write(f"{rank} | {node} | {centrality:.8f}\n")
            print("Salvamento concluído.")

        return sorted_vertices[:k]
  
class UndirectedGraph(BaseGraph):
    def __str__(self):
        return f"[NÃO DIRECIONADO]: Nº de vértices: {self.order} | Nº de arestas: {self.size}"

    def add_edge(self, u, v, peso):
        self.add_node(u)
        self.add_node(v)

        if peso >= 0:
            if not self.has_edge(u, v):
                self.adjacency_list[u].append((v, peso))
                self.adjacency_list[v].append((u, peso))
                self.size += 1
            else:
                self.update_weight(u, v, peso)
        else:
            print("Peso inferior a 0")

    def remove_node(self, u):
        if u in self.adjacency_list:
            for vertice in list(self.adjacency_list.keys()):
                for vizinho in self.adjacency_list[vertice][:]:
                    if vizinho[0] == u:
                        self.adjacency_list[vertice].remove(vizinho)
            
            self.size -= len(self.adjacency_list[u])
            del self.adjacency_list[u]
            self.order -= 1

    def remove_edge(self, u, v):
        if self.has_edge(u, v):
            for vizinho in self.adjacency_list[u][:]:
                if v == vizinho[0]:
                    self.adjacency_list[u].remove(vizinho)
                    break
            
            for vizinho in self.adjacency_list[v][:]:
                if u == vizinho[0]:
                    self.adjacency_list[v].remove(vizinho)
                    break
            
            self.size -= 1

    def degree(self, u):
        return len(self.adjacency_list[u]) if u in self.adjacency_list else 0

    def update_weight(self, u, v, novo_peso):
        if self.has_edge(u, v):
            for i, vizinho in enumerate(self.adjacency_list[u]):
                if vizinho[0] == v:
                    self.adjacency_list[u][i] = (v, novo_peso)
                    break
            
            for i, vizinho in enumerate(self.adjacency_list[v]):
                if vizinho[0] == u:
                    self.adjacency_list[v][i] = (u, novo_peso)
                    break

    def components_count(self):
        if self.order == 0:
            return 0

        visitados = set()
        componentes = 0
        stack = Stack()

        for vertice in self.adjacency_list:
            if vertice not in visitados:
                componentes += 1
                stack.push(vertice)
                visitados.add(vertice)

                while not stack.is_empty():
                    atual = stack.pop()
                    
                    for vizinho, _ in self.adjacency_list[atual]:
                        if vizinho not in visitados:
                            visitados.add(vizinho)
                            stack.push(vizinho)

        return componentes
                
    def degree_centrality(self, u):
        if self.order <= 1:
            return 0.0
        
        return self.degree(u) / (self.order - 1)
    
    def get_top_k_by_degree_centrality(self, k=10):
      all_centralities = {
        u: self.degree_centrality(u) for u in self.adjacency_list
      }

      sorted_vertices = sorted(all_centralities.items(), key=lambda item: item[1], reverse=True)

      return sorted_vertices[:k]
    
    def get_degree_distribution(self):
        distribution = defaultdict(int)
        
        for u in self.adjacency_list:
            degree = self.degree(u)
            distribution[degree] += 1

        return dict(sorted(distribution.items()))
    
    def plot_degree_distribution(self, filename='u_graph_degree_dist.png', title='Distribuição de Graus (Não Direcionado)'):
        distribution = self.get_degree_distribution()
        
        degrees = list(distribution.keys())
        counts = list(distribution.values())

        plt.figure(figsize=(14, 7))
        plt.bar(degrees, counts, log=True, color='purple')
        plt.title(title, fontsize=18)
        plt.xlabel('Grau', fontsize=14)
        plt.ylabel('Nº de Vértices', fontsize=14)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        plt.tight_layout()
        plt.savefig(filename)
        print(f"Gráfico da distribuição salvo como '{filename}'")

    def closeness_centrality(self, u):
        return _calculate_closeness_worker(u)

    def get_top_k_by_closeness_centrality(self, k=10, save_to_file=None):
        nodes = list(self.adjacency_list.keys())
        
        with ProcessPoolExecutor(max_workers=os.cpu_count(), initializer=init_worker, initargs=(self.adjacency_list, self.order)) as executor:
            centralities = executor.map(_calculate_closeness_worker, nodes)
            all_centralities = dict(zip(nodes, centralities))

        sorted_vertices = sorted(all_centralities.items(), key=lambda item: item[1], reverse=True)

        if save_to_file:
            print(f"Salvando todos os resultados de centralidade em '{save_to_file}'...")
            with open(save_to_file, 'w', encoding='utf-8') as f:
                f.write("Rank | Nome | Centralidade de Proximidade\n")
                f.write("-------------------------------------------\n")
                for rank, (node, centrality) in enumerate(sorted_vertices, 1):
                    # Usamos mais casas decimais para o arquivo de dados completo
                    f.write(f"{rank} | {node} | {centrality:.8f}\n")
            print("Salvamento concluído.")

        return sorted_vertices[:k]
