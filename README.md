# Neural Lab — Première NSI
Laboratoire autonome de réseaux de neurones. Ouvrir index.html dans Firefox ou Chrome ; aucun serveur, aucune connexion, aucun service externe nécessaire. Les missions Python nécessitent NumPy et Matplotlib (python -m pip install numpy matplotlib).

## Déploiement GitHub Pages
Créer le dépôt nsi-neural-network-lab, copier le contenu de ce dossier à la racine du dépôt, effectuer un commit sur main, puis Settings > Pages > Deploy from a branch > main > / (root) > Save. Ne pas publier les corrigés enseignant. L'adresse prévue si le dépôt est sous antigone13090 est https://antigone13090.github.io/nsi-neural-network-lab/ (non active tant que Pages n'est pas configuré).

## Technique
Moteur JavaScript : descente de gradient par lot complet, perte BCE, activation cachée tanh, sortie sigmoïde. Aucun stockage local ni transmission par le code. Les hôtes web peuvent toutefois avoir leurs propres journaux. Les graphes utilisent le modèle réel et non des fonctions simulées. Les scripts élève comportent volontairement des TODO.
