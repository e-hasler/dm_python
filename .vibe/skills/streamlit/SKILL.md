---
name: streamlit
description: "Aide-mémoire des fonctions Streamlit utilisées pour afficher une roue interactive, la palette d'un type et ses images Pokémon."
---

# Interface Streamlit : aide-mémoire des fonctions

Utilise ces fonctions pour construire l'interface demandée. Garde le HTML/CSS dans le composant intégré et ne l'affiche pas comme du texte brut.

| Pour faire… | Fonction à utiliser |
|---|---|
| Afficher le titre ou une courte explication | `st.title(...)`, `st.write(...)` |
| Ajouter une roue dessinée en HTML/CSS intégré | `st.components.v1.html(html, height=...)` |
| Déclencher le tirage avec un bouton | `st.button("Faire tourner la roue")` |
| Choisir un type au hasard côté Python | `random.choice(types)` |
| Conserver le type tiré entre les reruns | `st.session_state["type_selectionne"]` |
| Rafraîchir l'application après le tirage | `st.rerun()` |
| Afficher plusieurs éléments côte à côte | `st.columns(...)` |
| Montrer une image locale avec un libellé | `st.image(chemin, caption=nom, width=...)` |
| Mettre en cache des données ou un traitement | `@st.cache_data` |
| Afficher un avertissement ou une erreur sans interrompre l'application | `st.warning(...)`, `st.error(...)` |

La roue doit rester sans texte, son pointeur est fixe et la sélection aléatoire doit porter sur un type. Affiche ensuite la palette enregistrée dans la colonne `couleurs` (cinq couleurs si disponibles) et les images locales des Pokémon de ce type. N'invente pas les couleurs manquantes.