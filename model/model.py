import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._grafo = nx.Graph()
        self._allNodes = []
        self._idMapCircuiti = {}

    def getYears(self):
        return DAO.getAllYears()

    def buildGraph(self, minY, maxY):
        self._grafo.clear()
        self._allNodes = DAO.getAllCircuits()
        for n in self._allNodes:
            for y in range(minY+1, maxY):
                res = DAO.getResultsCircuitByYear(n.circuitId, y)
                if len(res) > 0:
                    n.results[y] = DAO.getResultsCircuitByYear(n.circuitId, y)

        self._grafo.add_nodes_from(self._allNodes)

        for n1 in self._allNodes:
            for n2 in self._allNodes:
                if n1.circuitId < n2.circuitId and self.calcolaPesoArco(n1,n2) > 0:
                    peso = self.calcolaPesoArco(n1,n2)
                    self._grafo.add_edge(n1, n2, weight=peso)

    def calcolaPesoArco(self,n1,n2):
        peso = 0
        if (len(n1.results.values()) == 0 or len(n2.results.values()) == 0):
            return peso

        for y in n1.results.values():
            for d in y:
                if d.time is not None:
                    peso +=1

        for y in n2.results.values():
            for d in y:
                if d.time is not None:
                    peso += 1

        return peso

    def getGraphDetails(self):
        return self._grafo.number_of_nodes(), self._grafo.number_of_edges()







