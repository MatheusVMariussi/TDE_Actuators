class Stack:
    def __init__(self):
        self.items = []
    
    def push(self, item):
        self.items.append(item)
    
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None
    
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None
    
    def is_empty(self):
        return len(self.items) == 0
    
    def size(self):
        return len(self.items)

class Tarjan:
    def __init__(self, graph):
        self.graph = graph
        self.indices = {}
        self.low_link = {}
        self.on_stack = set()
        self.stack = Stack()
        self.componentes = 0
        self.index = 0

    def tarjan(self, v):
        self.indices[v] = self.index
        self.low_link[v] = self.index
        self.index += 1
        self.stack.push(v)
        self.on_stack.add(v)

        for vizinho, _ in self.graph.adjacency_list[v]:
            if vizinho not in self.indices:
                self.tarjan(vizinho)
                self.low_link[v] = min(self.low_link[v], self.low_link[vizinho])
            elif vizinho in self.on_stack:
                self.low_link[v] = min(self.low_link[v], self.indices[vizinho])

        if self.low_link[v] == self.indices[v]:
            while True:
                w = self.stack.pop()
                self.on_stack.remove(w)
                if w == v:
                    break
            self.componentes += 1

    def count_components(self):
        for vertice in self.graph.adjacency_list:
            if vertice not in self.indices:
                self.tarjan(vertice)
        return self.componentes 