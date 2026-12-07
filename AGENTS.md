# Objectif

Ce projet se base sur les données du site https://pokemondb.net/pokedex/all. L'objectif est d'obtenir une interface streamlit qui propose à l'utilisateur de faire tourner une roue pour obtenir un type de Pokemon, et qui affiche ensuite les principales couleurs de ce type de Pokemons avec leurs images.

# Structure

```text
.vibe/
├── config.toml                 # Configuration de l'agent principal
└── agents/
	├── scrapeur.toml             # Scrape la page web
	├── extracteur.toml           # Extrait les informations nécessaires et les sauvegarde
	└── developeur.toml           # Fait l'interface Streamlit
agents_code/
├── scrape.py                      # Code de l'agent scrapeur
├── extract.py                     # Code de l'agent extracteur
└── develop.py                     # Code de l'agent developeur
agents_results/ # Résultats produits par les agents
├── vibe_all_content.txt          # Tout le contenu de la page Web
└── vibe_pokemon_donnees.parquet  # Données nécessaires pour construire l'interface Streamlit
```

## Méthode et délégation

Suis cette méthode :
1. Demande à l'agent scrapeur.toml de scrape la page https://pokemondb.net/pokedex/all, puis d'enregistrer le résultat dans `agents_results/vibe_all_content.txt`.
2. Demande à l'agent extracteur.toml d'extraire les données de `agents_results/vibe_all_content.txt`, de les récapituler dans un Dataframe, d'en extraire les informations nécessaires et de sauvegarder le dataframe final dans `agents_results/vibe_pokemon_donnees.parquet`.
3. Demande à l’agent developeur.toml de faire l'interface interactive Streamlit.

## Interdits

Tu as le droit de lire uniquement les fichiers mentionnés ci-dessus. En particulier, tu n'as PAS le droit d'accéder à ces fichiers-ci :
```
dm_python_s1.ipynb
charizard.txt
content_all.txt
content_bulbasaur.txt
donnees/*
```
Tu n'as le droit de modifier AUCUN fichier.

## Python

- uv add, uv run python, uv run pytest. Jamais pip, Jamais python seul.