class GrafoArestas:
    def __init__(self, direcionado: bool = False):
        self.direcionado = direcionado
        self.vertices = set()
        self.arestas = []

    def adicionar_vertice(self, v):
        self.vertices.add(v)
        return True

    def remover_vertice(self, v):
        if v not in self.vertices:
            raise KeyError(f"O vértice {v} não existe.")
        self.vertices.remove(v)
        self.arestas = [(a, b) for (a, b) in self.arestas if a != v and b != v]
        return True

    def adicionar_aresta(self, u, v):
        if u not in self.vertices or v not in self.vertices:
            raise KeyError("Um ou ambos os vértices não existem.")
        if (u, v) in self.arestas or (not self.direcionado and (v, u) in self.arestas):
            return False
        self.arestas.append((u, v))
        return True

    def remover_aresta(self, u, v):
        if (u, v) in self.arestas:
            self.arestas.remove((u, v))
        elif not self.direcionado and (v, u) in self.arestas:
            self.arestas.remove((v, u))
        else:
            raise KeyError(f"Aresta {u}->{v} não existe.")
        return True

    def grau(self, v):
        if v not in self.vertices:
            raise KeyError(f"Vértice {v} não existe.")
        grau_saida = sum(1 for (a, b) in self.arestas if a == v)
        if not self.direcionado:
            grau_entrada = sum(1 for (a, b) in self.arestas if b == v and a != v)
            return grau_saida + grau_entrada
        grau_entrada = sum(1 for (a, b) in self.arestas if b == v)
        return f"Entrada: {grau_entrada}, Saída: {grau_saida}"

    def existe_aresta(self, u, v):
        return (u, v) in self.arestas or (not self.direcionado and (v, u) in self.arestas)

    def vizinhos(self, v):
        if v not in self.vertices:
            raise KeyError(f"Vértice {v} não existe.")
        viz = set()
        for (a, b) in self.arestas:
            if a == v:
                viz.add(b)
            if not self.direcionado and b == v:
                viz.add(a)
        return list(viz)

    def caminho(self, percurso):
        if not percurso:
            return False
        for a, b in zip(percurso, percurso[1:]):
            if not self.existe_aresta(a, b):
                return False
        return True

    def __str__(self):
        tipo = "Grafo Dirigido" if self.direcionado else "Grafo Não Dirigido"
        texto = tipo + "\nVértices: " + ", ".join(sorted(self.vertices)) + "\n"
        texto += "Arestas:\n"
        for (a, b) in self.arestas:
            texto += f"  {a} -> {b}\n"
        return texto
