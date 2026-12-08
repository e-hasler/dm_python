---
name: scrape
description: "Aide-mémoire des fonctions du projet pour récupérer des pages, lire leur HTML et télécharger des images."
---

# Scraping : aide-mémoire des fonctions

Utilise ces fonctions pour la collecte web. Respecte `robots.txt`, l'identification du client et le délai de 2 secondes entre les requêtes vers le site.

| Pour faire… | Fonction à utiliser |
|---|---|
| Construire un chemin de fichier avec plusieurs éléments | `os.path.join(dossier, nom)` |
| Vérifier si un fichier existe déjà | `os.path.exists(chemin)` |
| Envoyer une requête HTTP à une page | `requests.get(url, headers={"User-Agent": "Eleo"}, timeout=2)` |
| Vérifier le résultat HTTP | `response.status_code` |
| Lire le HTML d'une réponse | `response.content` ou `response.text` |
| Lire ou écrire un fichier texte local | `open(chemin, "r")` / `open(chemin, "w")`, puis `.read()` / `.write(...)` |
| Analyser du HTML | `BeautifulSoup(contenu, "html.parser")` |
| Trouver le premier élément correspondant | `soup.find(...)` ou `element.find(...)` |
| Trouver plusieurs éléments correspondants | `soup.find_all(...)` |
| Lire le texte d'un élément | `element.get_text()` ou `element.text` |
| Lire un attribut HTML | `element.get("src")` ou `element["href"]` |
| Garder séparés les types représentés par plusieurs liens dans une cellule | `type_names = [a.get_text(strip=True) for a in type_cell.find_all("a")]`, puis `"/".join(type_names)` |
| Construire une URL absolue depuis un lien relatif | `urljoin(base_url, lien)` |
| Attendre entre deux requêtes | `time.sleep(2)` |
| Télécharger une image dans un fichier local | `request.urlretrieve(url, chemin)` |
| Ajouter un User-Agent aux téléchargements avec `urllib` | `request.build_opener()`, `opener.addheaders`, puis `request.install_opener(opener)` |

Pour les images, ne télécharge que l'illustration demandée, vérifie si le fichier existe déjà et signale les échecs au lieu de fabriquer des données. Utilise les chemins locaux produits par le collecteur dans les étapes suivantes.