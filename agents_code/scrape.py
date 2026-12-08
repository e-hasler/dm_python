#!/usr/bin/env python3
"""
Script pour récupérer les 100 premiers Pokémon distincts depuis pokemondb.net,
télécharger leurs illustrations principales et enregistrer les données dans un fichier Parquet.
"""

import os
import time
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from urllib import request as urlrequest
import pandas as pd

# Configuration
BASE_URL = "https://pokemondb.net"
MAIN_PAGE_URL = f"{BASE_URL}/pokedex/all"
POKEDEX_URL_TEMPLATE = f"{BASE_URL}/pokedex/{{}}"

# Chemins des dossiers
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)
RESULTS_DIR = os.path.join(PROJECT_DIR, "agents_results")

# Créer le dossier de résultats s'il n'existe pas
os.makedirs(RESULTS_DIR, exist_ok=True)

# Chemin pour sauvegarder le HTML de la page principale
HTML_SAVE_PATH = os.path.join(RESULTS_DIR, "vibe_all_content.txt")

# User-Agent pour les requêtes
USER_AGENT = "Eleo"

# Délai entre les requêtes (2 secondes)
REQUEST_DELAY = 2


def fetch_page(url):
    """Récupère le contenu d'une page web."""
    # Pokémon Database demande un délai minimal de deux secondes entre les requêtes.
    time.sleep(REQUEST_DELAY)
    headers = {"User-Agent": USER_AGENT}
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.content
    except requests.RequestException as e:
        print(f"Erreur lors de la récupération de {url}: {e}")
        return None


def save_html(content, filepath):
    """Sauvegarde le contenu HTML dans un fichier."""
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content.decode("utf-8"))
        print(f"HTML sauvegardé dans {filepath}")
    except Exception as e:
        print(f"Erreur lors de la sauvegarde du HTML: {e}")


def extract_pokemon_list(html_content):
    """Extrait la liste des Pokémon depuis le HTML de la page principale."""
    soup = BeautifulSoup(html_content, "html.parser")
    
    # Trouver tous les liens avec la classe "ent-name" qui contiennent les noms des Pokémon
    pokemon_links = []
    for a in soup.find_all("a", class_="ent-name", href=True):
        href = a["href"]
        # Extraire le nom du Pokémon depuis l'URL
        pokemon_name = href.split("/")[-1]
        if pokemon_name not in pokemon_links:
            pokemon_links.append(pokemon_name)
    
    # Garder les 100 premiers Pokémon distincts
    return pokemon_links[:100]


def get_pokemon_type_and_image(pokemon_name):
    """Récupère le type et l'URL de l'illustration principale d'un Pokémon."""
    pokemon_url = POKEDEX_URL_TEMPLATE.format(pokemon_name)
    html_content = fetch_page(pokemon_url)
    
    if html_content is None:
        return None, None
    
    soup = BeautifulSoup(html_content, "html.parser")
    
    # Extraire le type
    type_element = soup.find("th", string="Type")
    if type_element:
        type_td = type_element.find_next_sibling("td")
        if type_td:
            # Les noms des types sont des liens adjacents : get_text(strip=True)
            # sur toute la cellule les concatène (ex. « GrassPoison »).
            type_names = []
            for type_link in type_td.find_all("a"):
                type_name = type_link.get_text(strip=True)
                if type_name:
                    type_names.append(type_name)
            type_text = "/".join(type_names)
        else:
            type_text = ""
    else:
        type_text = ""
    
    # Extraire l'illustration principale (première balise <img> dans <main>)
    main_element = soup.find("main")
    img_element = None
    if main_element:
        img_element = main_element.find("img")
    
    if img_element and img_element.get("src"):
        img_url = urljoin(BASE_URL, img_element["src"])
    else:
        img_url = None
    
    return type_text, img_url


def download_image(url, save_path):
    """Télécharge une image depuis une URL et la sauvegarde localement."""
    if os.path.exists(save_path):
        print(f"L'image {save_path} existe déjà, pas de téléchargement.")
        return True
    
    try:
        # Le téléchargement d'une image est aussi une requête au site.
        time.sleep(REQUEST_DELAY)
        # Configurer l'User-Agent pour le téléchargement
        opener = urlrequest.build_opener()
        opener.addheaders = [("User-Agent", USER_AGENT)]
        urlrequest.install_opener(opener)
        
        urlrequest.urlretrieve(url, save_path)
        print(f"Image téléchargée: {save_path}")
        return True
    except Exception as e:
        print(f"Erreur lors du téléchargement de {url}: {e}")
        return False


def main():
    print("Début du scraping...")
    
    # 1. Récupérer la page principale
    print("Récupération de la page principale...")
    main_page_content = fetch_page(MAIN_PAGE_URL)
    
    if main_page_content is None:
        print("Échec de la récupération de la page principale.")
        return
    
    # Sauvegarder le HTML de la page principale
    save_html(main_page_content, HTML_SAVE_PATH)
    
    # 2. Extraire les 100 premiers Pokémon distincts
    print("Extraction des Pokémon...")
    pokemon_list = extract_pokemon_list(main_page_content)
    print(f"Trouvés {len(pokemon_list)} Pokémon: {pokemon_list[:5]}")
    
    # 3. Récupérer les types et les URL des images pour chaque Pokémon
    print("Récupération des types et des images...")
    pokemon_data = []
    
    for i, pokemon_name in enumerate(pokemon_list):
        print(f"Traitement du Pokémon {i+1}/100: {pokemon_name}")
        
        # Récupérer le type et l'URL de l'image
        type_text, img_url = get_pokemon_type_and_image(pokemon_name)
        
        if type_text is None:
            print(f"Échec de la récupération des données pour {pokemon_name}.")
            continue
        
        # Télécharger l'image si une URL est disponible
        image_path = None
        if img_url:
            image_filename = f"{pokemon_name}.png"
            image_path = os.path.join(RESULTS_DIR, image_filename)
            download_success = download_image(img_url, image_path)
            if not download_success:
                image_path = None
        
        # Ajouter les données du Pokémon
        pokemon_data.append({
            "nom": pokemon_name,
            "type": type_text,
            "image": image_path
        })
    
    # 4. Créer le DataFrame et séparer les types
    print("Préparation du DataFrame...")
    df = pd.DataFrame(pokemon_data)
    
    # Garder uniquement les colonnes nom, type et image
    df = df[["nom", "type", "image"]]
    
    # Séparer les types pour obtenir un type par ligne
    df = df.assign(type=df["type"].str.split("/")).explode("type")
    
    # Nettoyer les types (supprimer les espaces)
    df["type"] = df["type"].str.strip()
    
    # 5. Enregistrer le DataFrame en Parquet
    parquet_path = os.path.join(RESULTS_DIR, "vibe_pokemon_donnees.parquet")
    df.to_parquet(parquet_path, index=False)
    print(f"DataFrame enregistré dans {parquet_path}")
    
    print("Scraping terminé avec succès!")


if __name__ == "__main__":
    main()
