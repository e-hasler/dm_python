---
name: images
description: "Référence concise aux fonctions PIL et NumPy du projet pour extraire et agréger les couleurs principales d'images Pokémon."
---

# Palettes d'images : aide-mémoire des fonctions

Utilise cette référence pour analyser les fichiers locaux d'images et agréger les couleurs par type. Une couleur est toujours représentée par trois entiers RGB.

| Pour faire… | Fonction à utiliser |
|---|---|
| Ouvrir un fichier image | `Image.open(chemin)` |
| Convertir l'image en RGB | `image.convert("RGB")` |
| Réduire l'image avant l'analyse | `image.thumbnail((100, 100))` |
| Réduire le nombre de couleurs candidates | `image.quantize(colors=32)` |
| Obtenir les couleurs et leurs nombres de pixels | `image.getcolors()` |
| Cumuler la fréquence d'une couleur entre plusieurs images | `if couleur in dico: dico[couleur] += nombre` ; sinon `dico[couleur] = nombre` |
| Trier les couleurs par fréquence décroissante | `comptes.sort(reverse=True)` |
| Convertir une couleur en tableau NumPy | `np.array(couleur)` |
| Écarter le fond clair | `couleur.min() > 240` |
| Mesurer la distance entre deux couleurs | `np.linalg.norm(couleur_a - couleur_b)` |
| Vérifier qu'une candidate est assez différente de toutes les couleurs retenues | `all(...)` avec une distance supérieure à `60` |
| Convertir un tableau NumPy RGB en liste pour stockage | `couleur.tolist()` |

Pour une couleur par type, additionne dans un dictionnaire les nombres de pixels de chaque couleur observée dans les images de ce type. Trie ensuite les comptes et conserve jusqu'à cinq couleurs suffisamment distinctes. Ignore ou signale les fichiers absents ou illisibles ; ne fabrique pas de couleurs.