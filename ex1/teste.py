from Adjacencia import Grafo

g = Grafo(direcionado=True)
g.adicionarAresta("A", "B")
g.adicionarAresta("A", "C")
g.adicionar("D")

print(g)
print("Vértices:", g.vertices())
print("Arestas:", g.arestas())
print("Grau de A:", g.grau("A"))
print("Existe aresta A->B?", g.existencia("A", "B"))
print("Caminho A-B-C:", g.caminho(["A", "B", "C"]))
