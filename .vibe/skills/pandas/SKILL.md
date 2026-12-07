---
name: pandas
description: "Aide à manipuler des DataFrames Pandas et à extraire des palettes avec PIL."
---

# Pandas et images Pokémon

Utilise cette skill pour transformer les données des Pokémons, lire le HTML et travailler sur les images. Utilise seulement les méthodes décrites dans cette skill. BeautifulSoup est autorisé pour lire le HTML.

Pour les fichiers Parquet, utilise `pd.read_parquet` et `DataFrame.to_parquet`, nécessaires aux fichiers d'entrée et de sortie du projet.

## Lire le HTML avec BeautifulSoup

- Lis le fichier avec `open(...)`.
- Crée la soupe avec `BeautifulSoup(contenu, "html.parser")`.
- Recherche des éléments avec `soup.find(...)`, `soup.find_all(...)` et `element.find(...)`.
- Lis le texte avec `element.text` ou `element.get_text()`.
- Lis un attribut avec `element["href"]` ou `element.get("src")`.
- Pour rendre une adresse relative complète, utilise `urljoin(base_url, lien)`.
- Tu peux utiliser les boucles, `append`, les listes et `pd.DataFrame(...)` pour assembler les données.

N'utilise pas `pd.read_html` ni d'autres méthodes de parsing HTML.

## Construire et examiner un DataFrame

- Construis un DataFrame avec `pd.DataFrame(...)`.
- Sélectionne une colonne avec `df["colonne"]` ou filtre des lignes avec une condition, par exemple `df[df["type"] == type_choisi]`.
- Ajoute une colonne avec `df["couleurs"] = ...`.
- Affiche un aperçu avec `df.head()`.
- Vérifie les valeurs manquantes avec `df.isna().sum()`.

## Séparer les types

Pour obtenir une ligne par couple Pokémon-type, utilise ce patron :

```python
df.assign(type=df["type"].str.split("/")).explode("type")
```

`str.split("/")` transforme la valeur d'un type double en liste, puis `explode("type")` crée une ligne pour chaque type.

## Compter et trier

- Utilise `df["colonne"].value_counts()` pour compter les valeurs.
- Utilise `df.value_counts(...)` lorsqu'il faut compter des combinaisons de colonnes.
- Utilise `reindex(index=...)` pour remettre les résultats dans l'ordre souhaité.
- Utilise `iloc[i]` pour accéder à une ligne par sa position.

## Lire les couleurs d'une image

Pour calculer une palette, utilise les méthodes suivantes de PIL et NumPy :

```python
im = Image.open(chemin).convert("RGB")
im.thumbnail((100, 100))
comptes = im.quantize(colors=32).convert("RGB").getcolors()
comptes.sort(reverse=True)
```

Chaque élément de `comptes` est un couple `(nombre, couleur)`, où `couleur` est un triplet RGB. Convertis le triplet avec `np.array`, écarte les couleurs de fond avec `c.min() > fond`, et compare les couleurs avec `np.linalg.norm(c - g)` et `all(...)` pour éviter de garder des couleurs trop proches. La palette peut être renvoyée avec `[c.tolist() for c in couleurs]`.

Pour comparer les couleurs de plusieurs images d'un même type, utilise des boucles et des dictionnaires pour cumuler les nombres de pixels par couleur. Trie ensuite la liste de comptes avec `.sort(reverse=True)`, puis applique le même test de distance avec `np.linalg.norm` et `all(...)` pour éviter les couleurs trop similaires.

## Règles

- Réutilise uniquement les méthodes et patrons documentés ici.
- Pour le traitement des images, conserve les couleurs au format RGB : une couleur est une liste de trois entiers.
- N'invente pas de valeurs quand une image ou une donnée manque.
