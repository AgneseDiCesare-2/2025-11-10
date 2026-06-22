from model.model import Model

model=Model()
model.buildGraph(1,5)
print("Numero nodi:", model.num_nodi())
print("Numero archi:", model.num_archi())

magg=model.get_ordinati()
for m in magg:
    print(f"{m[0].order_id} --> {m[1].order_id} - Peso: {m[2]}")
print("=====================================")
longest=model.get_longest_path(403)
for nodo in longest:
    print(nodo.order_id)

print("=====================================")
res=model.bestPath(403)
print(f"Il percorso di peso massimo è lungo {res[1]}")
for n in res[0]:
    print(n.order_id)