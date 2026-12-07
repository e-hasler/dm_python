---
name: pandas
description: "Aide à manipuler des DataFrames Pandas et à extraire des palettes avec PIL."
---

# Pandas et images Pokémon

Utilise cette skill pour transformer les données des Pokémons en DataFrame ou travailler sur les images. Tu dois rester sur ces méthodes : n'introduis pas d'autres fonctions pandas, PIL ou numpy dans les exemples.

## Construire et examiner un DataFrame

- Construis un DataFrame avec `pd.DataFrame(...)`.
- Sélectionne une colonne avec `df["colonne"]` ou filtre des lignes avec une condition, par exemple `df[df["type"] == type_choisi]`.
- Ajoute une colonne avec `df["couleurs"] = ...`.
- Affiche un aperçu avec `df.head()`.
- Vérifie les valeurs manquantes avec `df.isna().sum()`.

## Séparer les types

Pour obtenir une ligne par couple Pokémon-type, utilise exactement le patron vu dans le notebook :

```python
df.assign(type=df["type"].str.split("/")).explode("type")
```

`str.split("/")` transforme la valeur d'un type double en liste, puis `explode("type")` crée une ligne pour chaque type.

## Compter et trier

- Utilise `df["colonne"].value_counts()` pour compter les valeurs.
- Utilise `df.value_counts(...)` lorsqu'il faut compter des combinaisons de colonnes, comme dans le notebook.
- Utilise `reindex(index=...)` pour remettre les résultats dans l'ordre souhaité.
- Utilise `iloc[i]` pour accéder à une ligne par sa position.

## Lire les couleurs d'une image

Pour calculer une palette comme dans le notebook, utilise les méthodes suivantes de PIL et NumPy :

```python
im = Image.open(chemin).convert("RGB")
im.thumbnail((100, 100))
comptes = im.quantize(colors=32).convert("RGB").getcolors()
comptes.sort(reverse=True)
```

Chaque élément de `comptes` est un couple `(nombre, couleur)`, où `couleur` est un triplet RGB. Le notebook convertit le triplet avec `np.array`, écarte les couleurs de fond avec `c.min() > fond`, et compare les couleurs avec `np.linalg.norm(c - g)` et `all(...)` pour éviter de garder des couleurs trop proches. La palette peut être renvoyée avec `[c.tolist() for c in couleurs]`.

## Règles

- Réutilise les patrons ci-dessus.
- Pour le traitement des images, conserve les couleurs au format RGB : une couleur est une liste de trois entiers.
- N'invente pas de valeurs quand une image ou une donnée manque.
