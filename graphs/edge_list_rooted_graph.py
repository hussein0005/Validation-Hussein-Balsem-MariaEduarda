from core.rooted_graph import RootedGraph


class EdgeListRootedGraph(RootedGraph):

    def __init__(self, edges=None, roots=None):
        self._edges = edges
        self._roots = roots

    def roots(self):
        return self._roots

    def neighbors(self, vertex):

        neighbors = []

        if self._edges is not None:

            for source, destination in self._edges:

                if source == vertex:
                    neighbors.append(destination)

        return neighbors