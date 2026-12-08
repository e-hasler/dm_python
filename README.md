# Pokédex interactif — workflow multi-agents

Ce projet construit une application Streamlit à partir des données de [Pokémon Database](https://pokemondb.net/pokedex/all). L'utilisateur fait tourner une roue pour tirer un type de Pokémon, puis consulte sa palette de couleurs et les images associées.

Le travail est réparti entre des agents spécialisés. Chaque agent produit un **script Python intermédiaire** dans `agents_code/`, puis l'exécute. Les scripts effectuent les traitements déterministes et conservent les résultats sur disque : le modèle ne fait donc pas tout le scraping, l'extraction et l'analyse directement dans la conversation. Les fichiers Parquet servent de formats d'échange explicites entre les étapes.

## Architecture et flux de données

```mermaid
flowchart LR
	Web[Pokémon Database] --> Scrapeur
	Scrapeur[Agent scrapeur<br/>scrape.py] --> HTML[HTML local]
	Scrapeur --> Images[Images locales]
	Scrapeur --> P1[Parquet Pokémon]
	P1 --> Analyseur[Agent analyseur<br/>analyse.py]
	Images --> Analyseur
	Analyseur --> P2[Parquet enrichi avec couleurs]
	P2 --> Dev[Agent développeur<br/>develop.py]
	Images --> Dev
	Dev --> App[Interface Streamlit]
```

Ordre d'exécution : **scrapeur → analyseur → développeur**. Chaque étape commence lorsque les fichiers de sortie de l'étape précédente sont disponibles.

| Étape | Agent et script intermédiaire | Entrées | Sorties | Pourquoi cette étape existe |
|---|---|---|---|---|
| Collecter et extraire | `scrapeur.toml` → `agents_code/scrape.py` | Page du Pokédex et fiches individuelles | `agents_results/vibe_all_content.txt`, `agents_results/vibe_pokemon_donnees.parquet`, images `.png` locales | Isole les requêtes web, respecte le délai entre requêtes, conserve le HTML et transforme la sélection de Pokémon en données réutilisables. |
| Analyser les couleurs | `analyseur.toml` → `agents_code/analyse.py` | Parquet Pokémon et images locales | `agents_results/couleurs_vibe_pokemon_donnees.parquet` | Calcule une palette par type à partir des pixels; permet de refaire l'analyse sans re-scraper le site. |
| Construire l'interface | `developeur.toml` → `agents_code/develop.py` | Parquet enrichi et images locales | Application Streamlit | Sépare la présentation de la collecte et de l'analyse; l'application n'a pas besoin de re-télécharger les images. |

### Fichiers de données attendus

- `agents_results/vibe_all_content.txt` : copie locale du HTML de la page principale.
- `agents_results/vibe_pokemon_donnees.parquet` : colonnes `nom`, `type`, `image`; `image` contient le chemin local. La sélection porte sur les 100 premiers Pokémon distincts, et les types multiples sont séparés pour obtenir une ligne par couple Pokémon-type.
- `agents_results/<slug_pokemon>.png` : illustration principale téléchargée pour chaque Pokémon.
- `agents_results/couleurs_vibe_pokemon_donnees.parquet` : mêmes données, avec une colonne `couleurs` contenant jusqu'à cinq couleurs RGB pour le type de chaque ligne. Une palette peut être plus courte si les images ne fournissent pas suffisamment de couleurs distinctes.

## Agents et utilité

Les définitions des agents et leurs outils limités sont dans `.vibe/agents/`.

| Agent | Responsabilité | Limites et résultat vérifiable |
|---|---|---|
| `scrapeur` | Récupère la page principale, extrait les 100 premiers Pokémon distincts, consulte leurs fiches, télécharge les images et crée le premier DataFrame. | Respecte les règles du site et la pause de deux secondes. Produit le HTML, les images locales et le Parquet d'entrée. |
| `analyseur` | Lit le Parquet et les images locales, puis calcule les couleurs principales par type. | Ne fait aucune requête web et ne modifie pas les données sources. Produit le Parquet enrichi. |
| `developeur` | Crée l'interface Streamlit à partir du Parquet enrichi. | Ne scrape pas et ne modifie pas les Parquet. Affiche la roue, le type tiré, sa palette et les Pokémon correspondants. |

L'agent principal, configuré dans `.vibe/config.toml`, coordonne le workflow. Ses outils d'écriture sont désactivés dans cette configuration : les changements de code et la production des données sont délégués aux sous-agents.

## Skills et utilité

Les skills de `.vibe/skills/` sont des aide-mémoires concis au format « pour faire… / fonction à utiliser ». Ils donnent aux sous-agents les méthodes du projet sans recopier de longues listes de fonctions dans chaque fichier TOML.

| Skill | Agents concernés | Utilité |
|---|---|---|
| `scrape` | Scrapeur | Requêtes HTTP, respect de `robots.txt`, délai, lecture HTML avec BeautifulSoup et téléchargement local. |
| `pandas` | Scrapeur, analyseur, développeur | Création, filtrage et transformation de DataFrames, séparation des types et lecture/écriture Parquet. |
| `images` | Analyseur | Ouverture et réduction des images, quantification, comptage des pixels et sélection de couleurs RGB distinctes. |
| `streamlit` | Développeur | Composants d'interface, état de session, roue visuelle, affichage des palettes et des images. |

## Lancer le workflow

Installer les dépendances du projet avec `uv`, si nécessaire :

```bash
uv sync
```

Les agents créent et exécutent les scripts intermédiaires dans cet ordre :

```bash
uv run agents_code/scrape.py
uv run agents_code/analyse.py
uv run streamlit run agents_code/develop.py
```

Le premier script peut faire de nombreuses requêtes. Il doit attendre **deux secondes entre les requêtes** au site et réutiliser les images déjà présentes. Pour l'usage normal, déléguer les étapes aux agents décrits dans `.vibe/agents/`.

## État actuel des données

Après la correction du scrapeur, le fichier d'entrée contient 100 Pokémon distincts sur 148 lignes, avec 16 types normalisés. Par exemple, Bulbasaur apparaît sur deux lignes (`Grass` et `Poison`). Le fichier enrichi contient les quatre colonnes attendues et cinq couleurs pour chaque type dans cet échantillon.

## Technologies

Python, `requests`, BeautifulSoup, Pandas, NumPy, Pillow (PIL) et Streamlit. Utiliser `uv run`, `uv add` ou `uv pip` pour exécuter Python et gérer les dépendances; ne pas lancer `python` ou `pip` seuls.
