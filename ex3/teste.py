from arestas import GrafoArestas

g = GrafoArestas(direcionado=False)

g.adicionar_vertice("A")
g.adicionar_vertice("B")
g.adicionar_vertice("C")
g.adicionar_vertice("D")

g.adicionar_aresta("A", "B")
g.adicionar_aresta("A", "C")
g.adicionar_aresta("B", "D")

print(g)
print("Grau de A:", g.grau("A"))
print("Vizinhos de A:", g.vizinhos("A"))
print("Existe Aresta A->B?", g.existe_aresta("A", "B"))
print("Caminho A-B-D:", g.caminho(["A", "B", "D"]))
print("Caminho A-C-D:", g.caminho(["A", "C", "D"]))
