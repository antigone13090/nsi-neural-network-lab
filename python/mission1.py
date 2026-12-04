"""Mission 1 : neurone à seuil. Remplacer les TODO."""
def neurone(a, b, w1, w2, biais):
    z = ...  # TODO : somme pondérée + biais
    return ...  # TODO : 1 si z >= 0, sinon 0

if __name__ == "__main__":
    for a, b in [(0, 0), (0, 1), (1, 0), (1, 1)]:
        print(a, b, neurone(a, b, 1, 1, -0.5))
# TODO : essayer un autre biais et expliquer les résultats.
