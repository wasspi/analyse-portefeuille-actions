# =============================================================================
# PROJET : Analyse de Portefeuille d'Actions Technologiques
# Auteur : Prince Phaizan Wassa Irie
# Objectif : Récupération, stockage SQL et analyse de risque
# =============================================================================

# Importation des bibliothèques
import yfinance as yf
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# =============================================================================
# ÉTAPE 1 : RÉCUPÉRATION DES DONNÉES
# =============================================================================
print("=" * 60)
print("ÉTAPE 1 : Téléchargement des données boursières...")
print("=" * 60)

tickers = ['AAPL', 'MSFT', 'GOOGL']  # Apple, Microsoft, Google

donnees = yf.download(tickers, start='2021-01-01', end='2026-07-03')
donnees.to_csv('donnees_actions_tech.csv')
print("✓ Données sauvegardées dans 'donnees_actions_tech.csv'\n")

# =============================================================================
# ÉTAPE 2 : STOCKAGE DANS BASE DE DONNÉES SQL
# =============================================================================
print("=" * 60)
print("ÉTAPE 2 : Création de la base de données SQL...")
print("=" * 60)

conn = sqlite3.connect('portefeuille_actions.db')

# Créer la table
for ticker in tickers:
    df_ticker = donnees['Close'][ticker].reset_index()
    df_ticker.columns = ['Date', 'Prix_Clôture']
    df_ticker['Ticker'] = ticker
    df_ticker.to_sql('cours_actions', conn, if_exists='append', index=False)

print("✓ Base de données 'portefeuille_actions.db' créée avec succès\n")

# =============================================================================
# ÉTAPE 3 : CALCUL DES RENDMENTS ET VOLATILITÉ
# =============================================================================
print("=" * 60)
print("ÉTAPE 3 : Calcul des indicateurs de risque...")
print("=" * 60)

rendements = donnees['Close'].pct_change().dropna()

# Statistiques par action
for ticker in tickers:
    rendement_moyen = rendements[ticker].mean() * 252 * 100  # Annualisé
    volatilite = rendements[ticker].std() * (252**0.5) * 100  # Annualisé
    print(f"\n{ticker} :")
    print(f"  Rendement annuel moyen : {rendement_moyen:.2f}%")
    print(f"  Volatilité (risque) : {volatilite:.2f}%")

# =============================================================================
# ÉTAPE 4 : VISUALISATION
# =============================================================================
print("\n" + "=" * 60)
print("ÉTAPE 4 : Génération des graphiques...")
print("=" * 60)

plt.figure(figsize=(12, 6))
for ticker in tickers:
    plt.plot(rendements.index, rendements[ticker].cumsum(), label=ticker)
plt.title('Performance Cumulée des Actions Technologiques (2021-2026)')
plt.xlabel('Date')
plt.ylabel('Rendement Cumulé')
plt.legend()
plt.grid(True)
plt.savefig('performance_actions.png')
print("✓ Graphique sauvegardé : 'performance_actions.png'")

# Fermer la connexion SQL
conn.close()

print("\n" + "=" * 60)
print("PROJET TERMINÉ AVEC SUCCÈS ! ✓")
print("=" * 60)
print("\nFichiers créés :")
print("  - donnees_actions_tech.csv")
print("  - portefeuille_actions.db")
print("  - performance_actions.png")