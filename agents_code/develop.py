import streamlit as st
import pandas as pd
import random
import numpy as np
import math

# Charger les données
@st.cache_data
def load_data():
    df = pd.read_parquet('agents_results/couleurs_vibe_pokemon_donnees.parquet')
    return df

# Fonction pour convertir les couleurs en format hexadécimal
def rgb_to_hex(rgb_array):
    if isinstance(rgb_array, np.ndarray):
        rgb_array = rgb_array.tolist()
    if isinstance(rgb_array, list) and len(rgb_array) == 3:
        return '#{:02x}{:02x}{:02x}'.format(int(rgb_array[0]), int(rgb_array[1]), int(rgb_array[2]))
    return '#f0f0f0'

# Fonction pour obtenir les couleurs d'un type
def get_type_colors(df, type_name):
    type_df = df[df['type'] == type_name]
    if len(type_df) == 0:
        return []
    couleurs = type_df.iloc[0]['couleurs']
    if isinstance(couleurs, (list, np.ndarray)):
        hex_colors = []
        for color_array in couleurs[:5]:
            if isinstance(color_array, (np.ndarray, list)) and len(color_array) == 3:
                hex_colors.append(rgb_to_hex(color_array))
        return hex_colors
    return []

# Fonction pour obtenir tous les Pokémon d'un type
def get_type_pokemon(df, type_name):
    return df[df['type'] == type_name]

# Interface Streamlit
st.title("Roue de sélection de type Pokémon")

# Charger les données
try:
    df = load_data()
    types_uniques = df['type'].unique().tolist()
    num_types = len(types_uniques)
except Exception as e:
    st.error(f"Erreur lors du chargement des données: {e}")
    st.stop()

# Initialiser l'état de la session
if 'type_selectionne' not in st.session_state:
    st.session_state.type_selectionne = None

if 'spin_key' not in st.session_state:
    st.session_state.spin_key = 0

if 'final_rotation' not in st.session_state:
    st.session_state.final_rotation = 0

# Couleurs fixes pour la roue
fixed_colors = [
    '#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7',
    '#DDA0DD', '#98D8C8', '#F7DC6F', '#BB8FCE', '#85C1E9',
    '#F8C471', '#82E0AA', '#F1948A', '#7FB3D3', '#F8B739',
    '#52B788', '#FF79C6', '#5DADE2', '#A5DD9B', '#F9CA24',
    '#636E72', '#2ECC71', '#E74C3C', '#3498DB', '#9B59B6',
    '#1ABC9C'
]

# Obtenir une couleur fixe pour chaque type
colors = []
for i, type_name in enumerate(types_uniques):
    colors.append(fixed_colors[i % len(fixed_colors)])

# Générer les segments SVG pour la roue
svg_segments = []
for i, color in enumerate(colors):
    angle_per_segment = 360 / num_types
    start_angle = i * angle_per_segment
    end_angle = (i + 1) * angle_per_segment
    
    start_rad = math.radians(start_angle - 90)
    end_rad = math.radians(end_angle - 90)
    
    center_x, center_y = 150, 150
    radius = 130
    
    x1 = center_x + radius * math.cos(start_rad)
    y1 = center_y + radius * math.sin(start_rad)
    x2 = center_x + radius * math.cos(end_rad)
    y2 = center_y + radius * math.sin(end_rad)
    
    large_arc = 1 if angle_per_segment > 180 else 0
    
    segment = f"""
    <path d="M {center_x} {center_y} L {x1} {y1} A {radius} {radius} 0 {large_arc} 1 {x2} {y2} Z" 
          fill="{color}" stroke="#333" stroke-width="1"/>
    """
    svg_segments.append(segment)

# Afficher la roue
st.write("### Faites tourner la roue pour sélectionner un type!")

# Générer une rotation initiale aléatoire pour le spin
if st.session_state.spin_key > 0 and st.session_state.final_rotation == 0:
    full_rotations = random.randint(7, 12)
    extra_degrees = random.randint(0, 360)
    st.session_state.final_rotation = full_rotations * 360 + extra_degrees

# HTML/SVG pour la roue avec JavaScript pour ofrecer la position finale
html_roue = f"""
<style>
    @keyframes spin {{
        0% {{ transform: rotate(0deg); }}
        60% {{ transform: rotate({int(st.session_state.final_rotation * 0.6)}deg); }}
        100% {{ transform: rotate({st.session_state.final_rotation}deg); }}
    }}
    .wheel-spin {{
        animation: spin 3s ease-out forwards;
    }}
</style>
<div style="
    position: relative;
    width: 300px;
    height: 300px;
    margin: 20px auto;
">
    <svg id="pokemon_wheel" width="300" height="300" viewBox="0 0 300 300" style="
        position: absolute;
        z-index: 1;
        transform: rotate({st.session_state.final_rotation % 360}deg);
    ">
        {''.join(svg_segments)}
        <circle cx="150" cy="150" r="130" fill="none" stroke="#333" stroke-width="10" />
    </svg>
    <div style="
        position: absolute;
        top: -20px;
        left: 50%;
        width: 0;
        height: 0;
        border-left: 15px solid transparent;
        border-right: 15px solid transparent;
        border-bottom: 30px solid #FF0000;
        transform: translateX(-50%) rotate(180deg);
        z-index: 10;
    "></div>
    <div style="
        position: absolute;
        top: 50%;
        left: 50%;
        width: 60px;
        height: 60px;
        background: white;
        border-radius: 50%;
        transform: translate(-50%, -50%);
        z-index: 5;
        border: 2px solid #ccc;
    "></div>
</div>

<script>
const wheel = document.getElementById('pokemon_wheel');
const spinKey = {st.session_state.spin_key};
const finalRotation = {st.session_state.final_rotation};

if (spinKey > 0) {{
    // Réinitialiser la rotation
    wheel.style.transform = 'rotate(0deg)';
    void wheel.offsetWidth; // Force reflow
    wheel.classList.add('wheel-spin');
    
    // Après 3 secondes, appliquer la rotation finale et retirer la classe
    setTimeout(() => {{
        wheel.classList.remove('wheel-spin');
        wheel.style.transform = 'rotate(' + (finalRotation % 360) + 'deg)';
    }}, 3000);
}}
</script>
"""

st.components.v1.html(html_roue, height=350)

# Bouton pour faire tourner la roue
if st.button("Faire tourner la roue"):
    # Incrémenter spin_key pour déclencher l'animation
    st.session_state.spin_key += 1
    st.session_state.final_rotation = 0
    st.session_state.type_selectionne = None
    st.rerun()

# Après l'animation, déterminer le type sélectionné en fonction de l'angle final
if st.session_state.spin_key > 0 and st.session_state.type_selectionne is None and st.session_state.final_rotation > 0:
    import time
    time.sleep(3.1)  # Attendre la fin de l'animation
    
    # Calculer l'index du type en fonction de l'angle final
    final_angle = st.session_state.final_rotation % 360
    angle_per_segment = 360 / num_types
    type_index = int(final_angle / angle_per_segment)
    type_index = min(type_index, num_types - 1)  # Assurer que l'index est valide
    st.session_state.type_selectionne = types_uniques[type_index]
    st.session_state.spin_key = 0
    st.rerun()

# Afficher le résultat si un type est sélectionné
if st.session_state.type_selectionne:
    type_security = st.session_state.type_selectionne
    st.subheader(f"Type sélectionné: {type_security}")
    
    # Obtenir les couleurs du type
    couleurs_hex = get_type_colors(df, type_security)
    
    # Afficher les couleurs (si disponibles)
    if len(couleurs_hex) > 0:
        st.write("### Palette de couleurs:")
        cols = st.columns(min(5, len(couleurs_hex)))
        for i, color in enumerate(couleurs_hex[:5]):
            with cols[i]:
                st.markdown(f"<div style='width: 50px; height: 50px; background-color: {color}; border: 1px solid #000;'></div>", unsafe_allow_html=True)
                st.caption(f"{color}")
    
    # Obtenir les Pokémon du type sélectionné
    pokemon_type = get_type_pokemon(df, type_security)
    
    # Afficher les Pokémon
    st.write(f"### Pokémon de type {type_security}:")
    
    if len(pokemon_type) <= 3:
        cols = st.columns(len(pokemon_type))
    else:
        cols = st.columns(3)
    
    for i, (_, row) in enumerate(pokemon_type.iterrows()):
        with cols[i % 3]:
            try:
                st.image(row['image'], caption=row['nom'], width=150)
            except Exception as e:
                st.warning(f"Image introuvable pour {row['nom']}: {e}")
