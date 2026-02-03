import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns  # <-- Import de Seaborn

# Configuration du style Seaborn (rend tout plus joli automatiquement)
sns.set_theme(style="whitegrid", palette="muted")

# --- ÉTAPE 1 : CHARGEMENT ---
print("--- DÉMARRAGE DU PROJET ---")
try:
    df = pd.read_csv('animes.csv')
    print(f"✅ Chargement : {df.shape[0]} animés trouvés.")
except FileNotFoundError:
    print("❌ Erreur : Fichier 'animes.csv' introuvable.")
    exit()

# --- ÉTAPE 2 : NETTOYAGE & CALCULS ---
df['Date_Pub'] = pd.to_datetime(df['Date_Pub'], errors='coerce')
if 'Comm_Saison_3' in df.columns:
    df['Comm_Saison_3'] = df['Comm_Saison_3'].fillna("Non renseigné")

# Calcul des KPIs
df['Ecart'] = df['Note_Meilleur_Ep'] - df['Note_Pire_Ep']
df['Regularite'] = 10 - df['Ecart']
df['Score_Final'] = (df['Note_Globale'] * 0.5) + (df['Note_Meilleur_Ep'] * 0.2) + (df['Regularite'] * 0.3)
df['Score_Final'] = df['Score_Final'].round(2)

# --- ÉTAPE 3 : SEGMENTATION ---
def segmenter(row):
    if row['Score_Final'] >= 8.5 and row['Regularite'] >= 7:
        return "1. Chef-d'œuvre (Sûr)"
    elif row['Score_Final'] >= 7.8 and row['Regularite'] >= 6:
        return "2. Très bon & Stable"
    elif row['Note_Meilleur_Ep'] >= 9.0 and row['Regularite'] < 5.5:
        return "3. Culte mais risqué (Inégal)"
    elif row['Score_Final'] < 7.0:
        return "4. À éviter / Priorité basse"
    else:
        return "5. Qualité standard"

df['Categorie_Editoriale'] = df.apply(segmenter, axis=1)
df.to_csv('animes_resultats_finaux.csv', index=False)
print("✅ Calculs terminés et CSV sauvegardé.")

# --- ÉTAPE 4 : VISUALISATION 1 (MATPLOTLIB) ---
# (On garde ton graphique original ici pour la comparaison)
colors = {
    "1. Chef-d'œuvre (Sûr)": "#2ecc71",
    "2. Très bon & Stable": "#3498db",
    "3. Culte mais risqué (Inégal)": "#f1c40f",
    "4. À éviter / Priorité basse": "#e74c3c",
    "5. Qualité standard": "#95a5a6"
}
plt.figure(figsize=(12, 7))
for cat, color in colors.items():
    subset = df[df['Categorie_Editoriale'] == cat]
    plt.scatter(subset['Note_Globale'], subset['Score_Final'], label=cat, c=color, s=100, alpha=0.8, edgecolors='white')
plt.title('Matrice Matplotlib : Note Globale vs Score')
plt.legend()
plt.tight_layout()
plt.savefig('graphique_matplotlib.png')
print("✅ Graphique Matplotlib sauvegardé.")

# --- ÉTAPE 5 : VISUALISATION 2 (SEABORN DASHBOARD) ---
# C'est ici qu'on utilise Seaborn pour des graphiques statistiques avancés

fig = plt.figure(figsize=(18, 12))
plt.suptitle("📊 DASHBOARD ANALYTIQUE AVANCÉ (SEABORN)", fontsize=22, fontweight='bold')

# A. Distribution des Scores (Histogramme + Courbe de densité)
ax1 = fig.add_subplot(2, 2, 1)
sns.histplot(data=df, x='Score_Final', bins=15, kde=True, color='teal', ax=ax1)
ax1.set_title("Distribution des Scores Éditoriaux")
ax1.set_xlabel("Score Éditorial")
ax1.axvline(df['Score_Final'].mean(), color='red', linestyle='--', label='Moyenne')
ax1.legend()

# B. Boxplot (Boîte à moustaches) par Catégorie
# Idéal pour voir si nos catégories sont bien séparées
ax2 = fig.add_subplot(2, 2, 2)
order_cat = sorted(df['Categorie_Editoriale'].unique()) # Pour garder l'ordre 1, 2, 3...
sns.boxplot(data=df, x='Score_Final', y='Categorie_Editoriale', palette='viridis', order=order_cat, ax=ax2)
ax2.set_title("Dispersion des notes par Catégorie")
ax2.set_ylabel("")

# C. Barplot du Top 10 (Meilleur rendu visuel)
ax3 = fig.add_subplot(2, 1, 2)
top_10 = df.sort_values('Score_Final', ascending=False).head(10)
sns.barplot(data=top_10, x='Score_Final', y='Anime', palette='magma', ax=ax3)
ax3.set_title("🏆 TOP 10 OFFICIEL (Basé sur le Score Éditorial)")
ax3.set_xlim(8, 10) # Zoom sur les notes entre 8 et 10 pour mieux voir les écarts
ax3.bar_label(ax3.containers[0], fmt='%.2f', padding=3) # Ajoute le chiffre au bout de la barre

plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.savefig('dashboard_seaborn.png')
print("✅ Dashboard Seaborn sauvegardé ('dashboard_seaborn.png').")

print("\n--- FIN DU TRAITEMENT ---")