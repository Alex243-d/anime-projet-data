# 🎌 Anime Editorial Score - Aide à la Décision
**Projet Data Science de Scoring & Segmentation**

## 📌 Contexte Métier
Une plateforme de streaming souhaite identifier les animés "pépites" à mettre en avant. Le problème est que la **Note Globale** est souvent trompeuse (biaisée par la hype ou les fans hardcore). Nous avons besoin d'un indicateur de **fiabilité**.

## 🎯 Objectif
Créer un **Score Éditorial** composite qui pénalise les animés irréguliers (ceux avec des épisodes géniaux mais aussi des épisodes catastrophiques) pour garantir une expérience utilisateur sans frustration.

## 📊 Méthodologie
1. **Cleaning** : Traitement des données manquantes et formatage.
2. **Feature Engineering** :
   - `Ecart` : Différence entre le meilleur et le pire épisode.
   - `Regularite` : Inverse de l'écart.
   - `Score_Editorial` : (Note Globale × 60%) + (Régularité × 40%).
3. **Segmentation** : Classification automatique (Chef-d'œuvre, Risqué, À éviter).

## 🏆 Résultats Clés
- **Top Recommandation** : *Frieren: Beyond Journey's End* (Score: 8.74)
- **Attention** : *The Promised Neverland* a une bonne note globale (8.5) mais un score éditorial plombé par son irrégularité (Saison 2 décriée).

## 🛠️ Installation
1. Installer les dépendances : `pip install pandas seaborn matplotlib`
2. Lancer le notebook `analysis.ipynb`