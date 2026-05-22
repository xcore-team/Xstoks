# xstock - Système de Gestion d'Inventaire Avancé

`xstock` est un plugin robuste de gestion d'inventaire conçu pour le framework `xcore`. Il offre une solution modulaire et asynchrone pour le suivi des produits, de la logistique multi-sites et des analyses prédictives.

## 🚀 Fonctionnalités Clés

- **📦 Gestion Multi-sites :** Suivi des niveaux de stock et des stocks de sécurité à travers plusieurs entrepôts et points de vente.
- **🚚 Logistique & TMS :** Gestion des transferts inter-sites avec suivi précis des expéditions.
- **📊 Analyses Avancées :**
    - **Analyse ABC :** Classification automatique des stocks par valeur et importance.
    - **Prévisions :** Algorithmes de lissage exponentiel simple pour anticiper la demande.
- **⚙️ Automatisation :** Tâches d'arrière-plan pour les alertes de stock faible et la mise à jour périodique des prévisions.

## 🛠️ Stack Technique

- **Framework :** FastAPI & xcore plugin system.
- **ORM :** SQLAlchemy 2.0 (Types Mapped) avec `aiosqlite`.
- **Validation :** Pydantic v2.
- **Base de données :** SQLite (asynchrone).

## 📂 Structure du Projet

- `src/models/` : Schémas de base de données fortement typés.
- `src/repositories/` : Couche d'accès aux données (CRUD).
- `src/services/` : Logique métier, algorithmes de prévision et orchestration logistique.
- `src/routers/` : Points d'entrée API REST.
- `src/tasks.py` : Tâches planifiées (scheduler xcore).

## 🔧 Installation Rapide

1. Assurez-vous que l'environnement `xcore` est actif.
2. Placez le dossier `xstock` dans le répertoire `plugins/` de votre application hôte.
3. Installez les dépendances nécessaires :
   ```bash
   pip install fastapi sqlalchemy aiosqlite pydantic
   ```
4. Le framework détectera automatiquement le plugin via `plugin.yaml`.

## 📖 Développement

Le plugin utilise une architecture en couches. Lors de l'ajout de fonctionnalités :
1. Définissez le **Modèle** (SQLAlchemy).
2. Créez le **Repository** pour les interactions DB.
3. Implémentez la logique dans un **Service**.
4. Exposez la fonctionnalité via un **Router**.
