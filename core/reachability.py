from collections import deque
from core.rooted_graph import RootedGraph


def breadth_first_traversal(rootedGraph: RootedGraph):

    K = set()      # Sommets connus
    F = deque()    # Frontier : file FIFO
    I = True       # Phase d'initialisation

    while F or I:

        if I:
            N = rootedGraph.roots()
        else:
            N = rootedGraph.neighbors(F.popleft())

        I = False

        if N is not None:
            for n in N:
                if n not in K:
                    K.add(n)
                    F.append(n)

    return K


def breadth_first_search(rootedGraph: RootedGraph, on_entry, opaque):

    K = set()      # Sommets connus
    F = deque()    # Frontier : file FIFO
    I = True       # Phase d'initialisation

    while F or I:

        if I:
            N = rootedGraph.roots()
        else:
            N = rootedGraph.neighbors(F.popleft())

        I = False

        if N is not None:
            for n in N:
                if n not in K:

                    terminate = on_entry(n, opaque)

                    if terminate:
                        return opaque, K

                    K.add(n)
                    F.append(n)

    return opaque, K