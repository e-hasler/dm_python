#!/usr/bin/env python3
"""
Analyse des couleurs principales par type de Pokémon.
Lit le fichier Parquet, extrait les couleurs des images, et sauvegarde le DataFrame enrichi.
"""

import os
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image


def extraire_couleurs_principales(image_path, max_colors=32, thumbnail_size=(100, 100)):
    """Extrait les couleurs principales d'une image."""
    try:
        with Image.open(image_path) as img:
            # Convertir en RGB si nécessaire
            img = img.convert("RGB")
            # Réduire la taille pour accélérer le traitement
            img.thumbnail(thumbnail_size)
            # Réduire le nombre de couleurs
            img = img.quantize(colors=max_colors)
            # Obtenir les couleurs et leurs comptes
            couleurs = img.getcolors()
            if not couleurs:
                return []
            # Obtenir la palette RGB
            palette_img = img.getpalette()
            # Construire une liste de (count, [r, g, b])
            rgb_couleurs = []
            for count, index in couleurs:
                if index * 3 + 2 < len(palette_img):
                    r = palette_img[index * 3]
                    g = palette_img[index * 3 + 1]
                    b = palette_img[index * 3 + 2]
                    rgb_couleurs.append((count, [r, g, b]))
            return rgb_couleurs
    except (FileNotFoundError, IOError, OSError) as e:
        print(f"Erreur avec l'image {image_path}: {e}")
        return []


def calculer_palette_par_type(df):
    """Calcule une palette commune pour chaque type à partir des images associées."""
    # Initialiser un dictionnaire pour accumuler les couleurs par type
    couleurs_par_type = defaultdict(list)
    
    # Parcourir chaque ligne du DataFrame
    for _, row in df.iterrows():
        image_path = row["image"]
        type_pokemon = row["type"]
        
        # Extraire les couleurs de l'image
        couleurs = extraire_couleurs_principales(image_path)
        if not couleurs:
            print(f"Aucune couleur extraite pour {row['nom']} (type: {type_pokemon}, image: {image_path})")
            continue
        
        # Ajouter les couleurs au dictionnaire pour ce type
        couleurs_par_type[type_pokemon].extend(couleurs)
    
    # Calculer la palette finale pour chaque type
    palettes = {}
    for type_pokemon, couleurs in couleurs_par_type.items():
        if not couleurs:
            print(f"Aucune couleur disponible pour le type {type_pokemon}")
            palettes[type_pokemon] = []
            continue
        
        # Compter les occurrences de chaque couleur (en utilisant le compte * nombre d'images)
        comptage = defaultdict(int)
        for count, couleur in couleurs:
            # couleur est une liste [r, g, b]
            couleur_tuple = tuple(couleur)
            comptage[couleur_tuple] += count
        
        # Trier par fréquence décroissante
        couleurs_triees = sorted(comptage.items(), key=lambda x: x[1], reverse=True)
        
        # Extraire les couleurs et les filtrer pour qu'elles soient distinctes
        couleurs_distinctes = []
        for couleur_tuple, _ in couleurs_triees:
            couleur = np.array(couleur_tuple)
            # Vérifier que la couleur n'est pas trop claire (fond)
            if couleur.min() > 240:
                continue
            couleurs_distinctes.append(couleur)
        
        # Filtrer pour garder au maximum 5 couleurs distinctes
        palette = []
        for couleur in couleurs_distinctes:
            if len(palette) >= 5:
                break
            # Vérifier que la couleur est suffisamment différente des autres
            distincte = True
            for c in palette:
                if np.linalg.norm(couleur - c) < 40:  # Seuil réduit pour plus de sensibilité
                    distincte = False
                    break
            if distincte:
                palette.append(couleur)
        
        # Si on a moins de 5 couleurs, on signe qu'on en a moins
        if len(palette) < 5:
            print(f"Type {type_pokemon}: seulement {len(palette)} couleurs distinctes trouvées")
        
        # Convertir en liste de listes pour stockage (convertir explicitement en listes Python)
        palettes[type_pokemon] = [list(map(int, c)) for c in palette]
    
    return palettes


def main():
    # Chemins
    input_path = "agents_results/vibe_pokemon_donnees.parquet"
    output_path = "agents_results/couleurs_vibe_pokemon_donnees.parquet"
    
    # Lire le fichier Parquet
    df = pd.read_parquet(input_path)
    print(f"Fichier d'entrée lu: {input_path}")
    print(f"Colonnes: {df.columns.tolist()}")
    print(f"Nombre de lignes: {len(df)}")
    
    # Calculer les palettes par type
    palettes = calculer_palette_par_type(df)
    
    # Ajouter la colonne 'couleurs' au DataFrame
    df["couleurs"] = df["type"].map(palettes)
    
    # Vérifier que chaque ligne a bien une palette
    print("\nVérification des palettes :")
    for type_pokemon in df["type"].unique():
        palette = palettes.get(type_pokemon, [])
        print(f"Type {type_pokemon}: {len(palette)} couleurs")
    
    # Sauvegarder le DataFrame enrichi
    df.to_parquet(output_path, index=False)
    print(f"\nFichier de sortie enregistré: {output_path}")
    print(f"Colonnes finales: {df.columns.tolist()}")
    
    # Afficher un échantillon du résultat
    print("\nExemple de données enrichies:")
    print(df.head())
    
    print("\nTerminé.")


if __name__ == "__main__":
    main()
