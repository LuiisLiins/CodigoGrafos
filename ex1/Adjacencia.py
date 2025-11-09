from collections import defaultdict

class Grafo:
    def __init__(self, direcionado: bool = False):
        self.direcionado = direcionado
        self.adj = defaultdict(set)

    def adicionar(self, v):
        if v not in self.adj:
            self.adj[v] = set()
        return True

    def remover(self, v):
        if v not in self.adj:
            raise KeyError(f"O vértice {v} não existe.")
        del self.adj[v]
        for u, viz in self.adj.items():
            if v in viz:
                viz.remove(v)
        return True

    def adicionarAresta(self, u, v):
        self.adicionar(u)
        self.adicionar(v)
        self.adj[u].add(v)
        if not self.direcionado:
            self.adj[v].add(u)
        return True

    def removerAresta(self, u, v):
        if u not in self.adj or v not in self.adj:
            raise KeyError("Um ou ambos os vértices não existem.")
        if v in self.adj[u]:
            self.adj[u].remove(v)
        else:
            raise KeyError(f"Aresta {u}->{v} não existe.")
        if not self.direcionado and u in self.adj[v]:
            self.adj[v].remove(u)
        return True

    def grau(self, v):
        if v not in self.adj:
            raise KeyError(f"Vértice {v} não existe.")
        saida = len(self.adj[v])
        if not self.direcionado:
            return saida
        entrada = sum(1 for viz in self.adj.values() if v in viz)
        return f"Entrada: {entrada}, Saída: {saida}"

    def existencia(self, u, v):
        return u in self.adj and v in self.adj[u]

    def vizinhos(self, v):
        if v not in self.adj:
            raise KeyError(f"Vértice {v} não existe.")
        return set(self.adj[v])

    def caminho(self, path):
        if not path:
            return False
        it = iter(path)
        prev = next(it)
        if prev not in self.adj:
            return False
        for cur in it:
            if cur not in self.adj or cur not in self.adj[prev]:
                return False
            prev = cur
        return True

    def vertices(self):
        return list(self.adj.keys())

    def arestas(self):
        res = []
        seen = set()
        for u, viz in self.adj.items():
            for v in viz:
                if self.direcionado:
                    res.append((u, v))
                else:
                    chave = tuple(sorted((u, v)))
                    if chave not in seen:
                        res.append((u, v))
                        seen.add(chave)
        return res

    def grauVertices(self):
        return {v: self.grau(v) for v in self.adj.keys()}

    def __str__(self):
        texto = "Grafo Dirigido\n" if self.direcionado else "Grafo Não Dirigido\n"
        for u in sorted(self.adj.keys(), key=str):
            texto += f"{u} -> {sorted(self.adj[u], key=str)}\n"
        return texto
