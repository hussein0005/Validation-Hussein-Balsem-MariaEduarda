from graphs.edge_list_rooted_graph import EdgeListRootedGraph


def reader(filename):

    edges = []

    with open(filename, "r") as file:

        # Lire la première ligne et supprimer le commentaire
        first_line = file.readline().split("#")[0]

        # Récupérer les racines
        roots = [int(x) for x in first_line.split()]

        # Parcourir les arêtes
        for line in file:

            if line.strip():

                source, destination = line.split()

                edges.append((int(source), int(destination)))

    return EdgeListRootedGraph(edges, roots)