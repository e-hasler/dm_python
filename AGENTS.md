# Objectif

Ce projet se base sur les données du site https://pokemondb.net/pokedex/all. L'objectif est d'obtenir une interface streamlit qui propose à l'utilisateur de faire tourner une roue pour obtenir un type de Pokemon, et qui affiche ensuite les principales couleurs de ce type de Pokemons avec leurs images.

# Structure

```text
.vibe/
├── config.toml                 # Configuration de l'agent principal
├── skills/
│   ├── pandas/
│   │   └── SKILL.md             # Tableau des fonctions de manipulation des DataFrames
│   ├── scrape/
│   │   └── SKILL.md             # Tableau des fonctions de collecte et de lecture HTML
│   ├── images/
│   │   └── SKILL.md             # Tableau des fonctions PIL et NumPy pour les palettes
│   └── streamlit/
│       └── SKILL.md             # Tableau des fonctions de l'interface et de la roue
└── agents/
	├── scrapeur.toml             # Scrape, extrait les données et télécharge les images
	├── analyseur.toml            # Calcule les couleurs principales par type
	└── developeur.toml           # Fait l'interface Streamlit
agents_code/ # Scripts générés et exécutés par les agents
├── scrape.py                      # Scrape, extrait les Pokémon et télécharge les images
├── analyse.py                     # Code de l'agent analyseur
└── develop.py                     # Code de l'agent developeur
agents_results/ # Résultats générés pendant le workflow
├── vibe_all_content.txt          # Tout le contenu de la page Web
├── vibe_pokemon_donnees.parquet  # Données de 100 Pokémon distincts, une ligne par type
├── <slug_pokemon>.png             # Images téléchargées par l'agent scrapeur
└── couleurs_vibe_pokemon_donnees.parquet  # Données avec les couleurs principales par type
```

## Méthode et délégation

Suis cette méthode :
1. Demande en premier à l'agent scrapeur.toml de récupérer la page https://pokemondb.net/pokedex/all et de l'enregistrer dans `agents_results/vibe_all_content.txt`. Il extrait aussi les 100 premiers Pokémon distincts, télécharge leurs images dans `agents_results/` et enregistre dans `agents_results/vibe_pokemon_donnees.parquet` un DataFrame avec les colonnes `nom`, `type` et `image` (chemin local). Chaque type doit figurer sur sa propre ligne.
2. Quand il a fini, demande à l'agent analyseur.toml de lire `agents_results/vibe_pokemon_donnees.parquet`, d'ouvrir les images locales, de déterminer jusqu'à cinq couleurs principales de chaque type (sans en inventer si les images ne le permettent pas) et d'enregistrer le DataFrame enrichi dans `agents_results/couleurs_vibe_pokemon_donnees.parquet`.
3. Enfin, quand il a fini, demande à l'agent developeur.toml de créer l'interface interactive Streamlit à partir de `agents_results/couleurs_vibe_pokemon_donnees.parquet`.



## Critère de fin

Tu as fini quand l'agent développeur a lancé `uv run streamlit run agents_code/develop.py` et que le site tourne sans erreurs. Renvoie le lien localhost du site.


## Python

- uv add, uv run python, uv run pytest, uv pip install. Jamais pip, Jamais python seul.