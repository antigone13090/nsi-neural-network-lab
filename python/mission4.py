"""Mission 4 : réseau de neurones, compléter les TODO."""
import numpy as np

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([[0], [1], [1], [0]])

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

def entrainer(n=8, iterations=5000, lr=1., seed=0, observer=None):
    rng = np.random.default_rng(seed)
    W1, b1 = rng.normal(size=(2, n)), np.zeros(n)
    W2, b2 = rng.normal(size=(n, 1)), np.zeros(1)
    def predire(entrees):
        h = np.tanh(entrees @ W1 + b1)
        return sigmoid(h @ W2 + b2)
    for step in range(iterations):
        h = ...  # TODO : activation cachée (tanh)
        p = ...  # TODO : sortie (sigmoïde)
        if observer is not None:
            observer(step, p)
        d2 = ...  # TODO : (prédiction - attendu) / nombre d'exemples
        d1 = (d2 @ W2.T) * (1 - h**2)  # fourni : rétropropagation
        # TODO : mettre à jour W2, b2, W1, b1 par descente de gradient.
        # Indices : h.T @ d2 ; d2.sum(0) ; X.T @ d1 ; d1.sum(0).
        # Chaque paramètre doit être diminué de lr * son gradient.
    p = predire(X)
    if observer is not None:
        observer(iterations, p)
    return predire

if __name__ == '__main__':
    predire = entrainer()
    p = predire(X)
    print('Probabilités :', p.ravel())
    print('Classes :', (p >= 0.5).astype(int).ravel())
