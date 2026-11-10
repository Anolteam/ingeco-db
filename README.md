# 🗄️ INGECO CONNECT - Base de Données & Générateur de Données

Ce dépôt contient le schéma relationnel, les scripts de génération / insertion de données réalistes, ainsi que l'infrastructure Docker pour le projet **INGECO CONNECT** (Plateforme territoriale multiservices de la Seine-Saint-Denis - 93).

---

## 📁 Contenu du dépôt

- **`schema_ingeco_connect.sql`** : Schéma DDL complet comprenant 22 tables réparties sur les 9 espaces fonctionnels avec contraintes d'intégrité, clés étrangères et index de performance.
- **`generate_dataset.py`** : Script Python de génération d'un jeu de données réaliste de **100 000 enregistrements** respectant les règles métier (villes du 93, codes postaux, cohérence des clés étrangères).
- **`load_dataset.py`** : Script Python d'insertion en masse (batch insert via PyMySQL) avec gestion des transactions, déconnexion/reconnexion automatique des clés étrangères pour optimiser les performances.
- **`Dockerfile`** : Image Python 3.11 légère conteneurisant l'environnement d'exécution des scripts de génération et d'insertion.
- **`docker-compose.yml`** : Orchestration complète du service MariaDB 10.11, de l'application Python de génération/chargement automatique, et de phpMyAdmin.

---

## 🚀 Démarrage rapide avec Docker Compose

Pour lancer l'ensemble de la base de données et peupler automatiquement les 100 000 lignes :

```bash
docker compose up --build
```

### ⚙️ Ce qui est exécuté automatiquement :
1. **`db` (MariaDB 10.11)** démarre et initialise le schéma DDL via `schema_ingeco_connect.sql`.
2. Le `healthcheck` attend que MariaDB soit opérationnelle et prête à recevoir des connexions.
3. **`python_app`** se lance automatiquement :
   - Étape 1 : `generate_dataset.py` génère le fichier `donnees_ingeco_100k.json` (100 000 enregistrements).
   - Étape 2 : `load_dataset.py` insère par lots l'intégralité des 100 000 lignes dans MariaDB.
4. **`phpmyadmin`** est accessible immédiatement sur votre navigateur à l'adresse :
   - **URL** : [http://localhost:8080](http://localhost:8080)
   - **Serveur** : `db`
   - **Utilisateur** : `ingeco_user` (ou `root`)
   - **Mot de passe** : `ingeco_secret` (ou `root_password_93`)
   - **Base** : `ingeco_connect`

---

## 🛠️ Exécution locale manuelle (sans Docker)

Si vous souhaitez exécuter les scripts Python directement sur votre machine hôte :

```bash
# 1. Installer les dépendances
pip install pymysql cryptography

# 2. Générer le JSON de 100 000 enregistrements
python3 generate_dataset.py

# 3. Charger les données dans MariaDB/MySQL
python3 load_dataset.py
```
*(Variables d'environnement optionnelles : `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`)*