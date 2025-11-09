class GrafoMatriz:
    def __init__(self, direcionado: bool = False):
        self.direcionado = direcionado
        self.vertices = []
        self.matriz = []

    def adicionar_vertice(self, v):
        if v in self.vertices:
            return False
        self.vertices.append(v)
        for linha in self.matriz:
            linha.append(0)
        self.matriz.append([0] * len(self.vertices))
        return True

    def remover_vertice(self, v):
        if v not in self.vertices:
            raise KeyError(f"O vértice {v} não existe.")
        i = self.vertices.index(v)
        self.matriz.pop(i)
        for linha in self.matriz:
            linha.pop(i)
        self.vertices.remove(v)
        return True

    def adicionar_aresta(self, u, v):
        if u not in self.vertices or v not in self.vertices:
            raise KeyError("Um ou ambos os vértices não existem.")
        i, j = self.vertices.index(u), self.vertices.index(v)
        self.matriz[i][j] = 1
        if not self.direcionado:
            self.matriz[j][i] = 1
        return True

    def remover_aresta(self, u, v):
        if u not in self.vertices or v not in self.vertices:
            raise KeyError("Um ou ambos os vértices não existem.")
        i, j = self.vertices.index(u), self.vertices.index(v)
        if self.matriz[i][j] == 0:
            raise KeyError(f"Aresta {u}->{v} não existe.")
        self.matriz[i][j] = 0
        if not self.direcionado:
            self.matriz[j][i] = 0
        return True

    def grau(self, v):
        if v not in self.vertices:
            raise KeyError(f"Vértice {v} não existe.")
        i = self.vertices.index(v)
        saida = sum(self.matriz[i])
        if not self.direcionado:
            return saida
        entrada = sum(linha[i] for linha in self.matriz)
        return f"Entrada: {entrada}, Saída: {saida}"

    def existe_aresta(self, u, v):
        if u not in self.vertices or v not in self.vertices:
            return False
        i, j = self.vertices.index(u), self.vertices.index(v)
        return self.matriz[i][j] == 1

    def vizinhos(self, v):
        if v not in self.vertices:
            raise KeyError(f"Vértice {v} não existe.")
        i = self.vertices.index(v)
        return [self.vertices[j] for j, val in enumerate(self.matriz[i]) if val == 1]

    def caminho(self, percurso):
        if not percurso:
            return False
        for a, b in zip(percurso, percurso[1:]):
            if not self.existe_aresta(a, b):
                return False
        return True

    def __str__(self):
        texto = "Grafo Dirigido\n" if self.direcionado else "Grafo Não Dirigido\n"
        texto += "   " + "  ".join(self.vertices) + "\n"
        for i, v in enumerate(self.vertices):
            linha = "  ".join(str(x) for x in self.matriz[i])
            texto += f"{v}  {linha}\n"
        return texto
