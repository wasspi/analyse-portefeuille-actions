# 📊 Analyse de Portefeuille d'Actions Technologiques

Ce projet analyse la performance et le risque d'un portefeuille d'actions technologiques (Apple, Microsoft, Google) sur la période 2021-2026. Il combine la récupération de données financières, le stockage en base de données et l'analyse quantitative.

## 🚀 Fonctionnalités
- Récupération automatique des données boursières via l'API `yfinance`.
- Stockage structuré des données dans une base de données SQL (SQLite).
- Calcul d'indicateurs financiers : rendements annualisés et volatilité (risque).
- Visualisation graphique de la performance cumulée.

## 🛠️ Technologies utilisées
- **Langage :** Python
- **Librairies :** Pandas, Matplotlib, yfinance
- **Base de données :** SQLite (SQL)

## 📈 Résultats clés (2021-2026)
- **GOOGL** : Rendement annuel moyen de 31.11% (Volatilité : 31.15%)
- **AAPL** : Rendement annuel moyen de 20.25% (Volatilité : 27.76%)
- **MSFT** : Rendement annuel moyen de 15.05% (Volatilité : 26.60%)

## 💻 Comment lancer le projet
1. Installez les dépendances : `pip install yfinance pandas matplotlib`
2. Lancez le script : `python analyse_actions.py`