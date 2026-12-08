---
name: pandas
description: "Référence rapide aux opérations Pandas du projet Pokédex, sous forme de tâches et de fonctions."
---

# Pandas : aide-mémoire des fonctions

Utilise ces opérations pour les tableaux du projet. Pour le HTML, le scraping et les palettes d'images, consulte respectivement les skills `scrape` et `images`.

| Pour faire… | Fonction à utiliser |
|---|---|
| Créer un DataFrame à partir de lignes extraites | `pd.DataFrame(lignes)` |
| Lire le fichier Parquet d'entrée | `pd.read_parquet(chemin)` |
| Enregistrer un DataFrame en Parquet sans index | `df.to_parquet(chemin, index=False)` |
| Garder certaines colonnes | `df[["nom", "type", "image"]]` |
| Filtrer les lignes d'un type | `df[df["type"] == type_choisi]` |
| Séparer les types multiples en une ligne par type | `df.assign(type=df["type"].str.split("/")).explode("type")` |
| Ajouter une colonne | `df["couleurs"] = valeurs` |
| Compter les valeurs d'une colonne | `df["type"].value_counts()` |
| Compter des combinaisons de colonnes | `df.value_counts(...)` |
| Réordonner les résultats d'un comptage | `resultat.reindex(index=...)` |
| Examiner les premières lignes | `df.head()` |
| Vérifier les valeurs manquantes | `df.isna().sum()` |
| Accéder à une ligne par sa position | `df.iloc[i]` |
| Séparer les types multiples en une ligne par type | `df.assign(type=df["type"].str.split("/")).explode("type")`|

N'ajoute pas d'autres opérations Pandas sans nécessité. Si une valeur manque, ne l'invente pas.
