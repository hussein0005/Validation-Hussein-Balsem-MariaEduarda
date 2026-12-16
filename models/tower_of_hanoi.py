from core.rooted_graph import RootedGraph
from copy import deepcopy

class HanoiConfiguration(list):

    def __init__(self, nbStacks, nbDisks):
        list.__init__(
            self,
            [[nbDisks - i for i in range(nbDisks)]]
            + [[] for _ in range(nbStacks - 1)]
        )

    def __hash__(self):
        return hash(tuple(tuple(stack) for stack in self))

    def __eq__(self, conf):
        if not isinstance(conf, HanoiConfiguration):
            return NotImplemented

        return list.__eq__(self, conf)


class TowerOfHanoi(RootedGraph):

    def __init__(self, nbStacks, nbDisks):
        self.nbStacks = nbStacks
        self.nbDisks = nbDisks

    def roots(self):
        return [HanoiConfiguration(self.nbStacks, self.nbDisks)]

    def is_valid_move(self, state, source, destination):

        # Impossible de se deplacer vers la meme tour
        if source == destination:
            return False

        # Impossible de prendre un disque d'une tour vide
        if not state[source]:
            return False

        # Si la destination est vide, le mouvement est valide
        if not state[destination]:
            return True

        # Le disque deplace doit etre plus petit
        return state[source][-1] < state[destination][-1]


    def move(self, state, source, destination):
        # Verifier si le deplacement est autorise
        if not self.is_valid_move(state, source, destination):
            return None

        # Creer une copie independante de la configuration
        new_state = deepcopy(state)

        # Retirer le disque de la tour source
        disk = new_state[source].pop()

        # Ajouter le disque a la tour destination
        new_state[destination].append(disk)

        # Retourner la nouvelle configuration
        return new_state
    def neighbors(self, state):
        neighbors = []
        #parcourir tout les tours de depart
        for source in range(self.nbStacks):
            #parcourir tout les tours de destination
            for destination in range(self.nbStacks):
                #verifie si le deplacement est autorise
                if self.is_valid_move(state, source, destination):
                    #generer la nouvelle conf apres le deplacement
                    new_state = self.move(state, source, destination)
                    #ajouer la conf aux voisins
                    neighbors.append(new_state)
        return neighbors
    def is_goal(self, state):
        #verifie si tous les disques sont sur la derniere tour
        return len(state[-1]) == self.nbDisks