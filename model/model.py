import copy

import networkx as nx
from database.DAO import DAO

class Model:
    def __init__(self):
        self._bestValue = None
        self._bestPath = None
        self._grafo=nx.DiGraph()
        self._idMap={}

    def getStores(self):
        return DAO.getAllStores()

    def getNodi(self):
        return self._grafo.nodes()

    def buildGraph(self, store_id, k):
        self._grafo.clear()
        self._idMap = {}

        nodi=DAO.getNodi(store_id)
        for nodo in nodi:
            self._idMap[nodo.order_id] = nodo
        self._grafo.add_nodes_from(nodi)

        archi=DAO.getArchi(store_id, k)

        for arco in archi:
            if arco[0] in self._idMap and arco[1] in self._idMap:
                nodo1=self._idMap[arco[0]]
                nodo2 = self._idMap[arco[1]]
                if nodo1.order_date<nodo2.order_date:
                    self._grafo.add_edge(nodo1, nodo2, weight=arco[2])
                elif nodo1.order_date>nodo2.order_date:
                    self._grafo.add_edge(nodo2, nodo1, weight=arco[2])
                #else:
                    #self._grafo.add_edge(nodo2, nodo1)
                    #self._grafo.add_edge(nodo1, nodo2)
        return

    def num_nodi(self):
        return len(self._grafo.nodes)

    def num_archi(self):
        return len(self._grafo.edges)

    def get_ordinati(self):
        archi_ordinati = sorted(self._grafo.edges.data("weight"), key=lambda x: x[2], reverse=True)
        return archi_ordinati[:5]

    def get_longest_path(self, source):
        nodo=self._idMap[source]
        archi = nx.dfs_edges(self._grafo, nodo)
        nodiDFS = []
        for u, v in archi:
            nodiDFS.append(v)
        return nodiDFS

    def bestPath(self, source):
        self._bestPath=[]
        self._bestValue=0

        parziale=[source]
        self._ricorsione(parziale)
        return self._bestPath, self._bestValue

    def _ricorsione(self, parziale):
        #controllo best case
        score=self._getScore(parziale)
        if score>self._bestValue:
            self._bestValue=score
            self._bestPath=copy.deepcopy(parziale)

        #hi

        #ricorsione
        for v in self._grafo.neighbors(parziale[-1]):
            if v not in parziale and self._isAdmissible(v, parziale):
                parziale.append(v)
                self._ricorsione(parziale)
                parziale.pop()

    def _isAdmissible(self, nodo, parziale):
        if len(parziale) == 1:
            return True
        #strett. decrescente
        if self._grafo[parziale[-1]][nodo]["weight"]<self._grafo[parziale[-2]][parziale[-1]]["weight"]:
            return True
        return False

    def _getScore(self, parziale):
        score = 0
        if len(parziale) == 1:
            return 0

        for i in range(len(parziale)-1):
            score += self._grafo[parziale[i]][parziale[i+1]]["weight"]
        return score

