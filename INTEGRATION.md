# Guide d'Intégration xstock

Ce document explique comment intégrer et configurer le plugin `xstock` au sein de l'écosystème `xcore`.

## 🔌 Point d'Entrée du Plugin

L'intégration se fait via la fonction `get_plugin` située dans `src/main.py`. Le framework `xcore` charge ce module au démarrage.

### Configuration (`plugin.yaml`)
Le fichier `plugin.yaml` définit l'identité du plugin :
- **Nom :** xstock
- **Version :** (définie dans le yaml)
- **Dépendances :** Liste des modules requis.

## 🛣️ Routage API

Toutes les routes du plugin sont préfixées par `/xstock/`. Les principaux endpoints incluent :
- `/xstock/products` : Gestion du catalogue.
- `/xstock/orders` : Flux de commandes.
- `/xstock/logistics` : Transferts et expéditions.
- `/xstock/analytics` : Rapports et prévisions.

## ⏳ Tâches Planifiées (Background Tasks)

`xstock` utilise le scheduler natif de `xcore` défini dans `src/tasks.py`. 
Les tâches automatiques configurées sont :
- **Vérification du Stock Faible :** S'exécute périodiquement pour générer des alertes basées sur les stocks de sécurité.
- **Mise à jour des Prévisions :** Recalcule les modèles de demande à intervalles réguliers.

## 💾 Gestion de la Base de Données

Le plugin initialise sa propre connexion via `aiosqlite`. Par défaut, les données sont stockées dans `stock.db`.
- **Modèle SQLAlchemy 2.0 :** Utilise le typage `Mapped` pour garantir l'intégrité des données avant l'insertion.
- **Asynchronisme :** Toutes les opérations sont non-bloquantes (`async/await`).

## 🛠️ Hooks & Extensions

Pour étendre les capacités de `xstock` :
1. **Services :** Vous pouvez injecter de nouveaux services dans `src/services/`.
2. **Schémas :** Les modèles Pydantic dans `src/schemas/` servent de contrat d'interface pour les intégrations tierces.
