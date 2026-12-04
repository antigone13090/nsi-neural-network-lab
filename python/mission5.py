"""Mission 5 : courbe de perte. Mission 4 doit être terminée."""
import numpy as np
import matplotlib.pyplot as plt
from mission4 import entrainer, y, X

etapes, pertes = [], []
def observer(step, p):
    p = np.clip(p, 1e-12, 1-1e-12)
    perte = -np.mean(y*np.log(p)+(1-y)*np.log(1-p))
    # TODO : ajouter step et perte aux listes appropriées.

predire = entrainer(observer=observer)
# TODO : tracer et légender la courbe (étapes, pertes), puis l'afficher.
print('Prédictions finales :', predire(X).ravel())
