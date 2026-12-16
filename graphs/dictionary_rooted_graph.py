from core.rooted_graph import RootedGraph


class DictionaryRootedGraph(RootedGraph):

    def __init__(self, graph=None, roots=None):
        self._graph = graph
        self._roots = roots

    def roots(self):
        return self._roots

    def neighbors(self, vertex):
        if self._graph is None:
            return None

        return self._graph.get(vertex)