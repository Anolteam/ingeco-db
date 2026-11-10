#!/usr/bin/env python3
"""
==============================================================================
INGECO CONNECT — CHARGEUR DE DONNÉES MYSQL / MARIADB
==============================================================================
Lit le fichier JSON généré (100 000 enregistrements) et l'insère en base
via des requêtes 'bulk insert' ultra-rapides et sécurisées.
==============================================================================
"""

import os
import sys
import json
import time

try:
    import pymysql
except ImportError:
    print("⚠️ Le module 'pymysql' n'est pas installé. Installation : pip install pymysql")
    sys.exit(1)

# Paramètres de connexion (surchargés par les variables d'environnement Docker)
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_USER = os.getenv("DB_USER", "ingeco_user")
DB_PASSWORD = os.getenv("DB_PASSWORD", "ingeco_secret")
DB_NAME = os.getenv("DB_NAME", "ingeco_connect")

JSON_FILE = os.getenv("JSON_FILE", "donnees_ingeco_100k.json")

def wait_for_mysql(max_retries=30, delay=2):
    """Attend que MySQL / MariaDB soit prêt à accepter les connexions."""
    print(f"⏳ Attente de disponibilité de MySQL sur {DB_HOST}:{DB_PORT}...")
    for i in range(max_retries):
        try:
            conn = pymysql.connect(
                host=DB_HOST,
                port=DB_PORT,
                user=DB_USER,
                password=DB_PASSWORD,
                database=DB_NAME,
                connect_timeout=3
            )
            conn.close()
            print(" Connected ! MySQL est opérationnel.")
            return True
        except Exception as e:
            time.sleep(delay)
            print(f"  ... tentative {i+1}/{max_retries} (en attente du serveur DB)")
    print("❌ Impossible de contacter MySQL après le délai imparti.")
    return False

def bulk_insert(cursor, table_name, rows, batch_size=1000):
    """Insère un tableau de dictionnaires par paquets (batch) optimisés."""
    if not rows:
        return 0

    columns = list(rows[0].keys())
    col_names = ", ".join([f"`{col}`" for col in columns])
    placeholders = ", ".join(["%s"] * len(columns))
    sql = f"INSERT INTO `{table_name}` ({col_names}) VALUES ({placeholders})"

    total_inserted = 0
    for i in range(0, len(rows), batch_size):
        batch = rows[i:i + batch_size]
        values = [tuple(row.get(col) for col in columns) for row in batch]
        cursor.executemany(sql, values)
        total_inserted += len(values)

    return total_inserted

def main():
    start_time = time.time()
    print("=" * 65)
    print(" INGECO CONNECT — INSERTION DES 100 000 DONNÉES EN BASE")
    print("=" * 65)

    # 1. Vérification du fichier JSON
    if not os.path.exists(JSON_FILE):
        print(f"⚠️ Fichier '{JSON_FILE}' introuvable. Exécution du générateur...")
        import generate_dataset
        generate_dataset.generate_all_data()

    print(f"📖 Chargement du fichier JSON '{JSON_FILE}' en mémoire...")
    with open(JSON_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    # 2. Attente de la base de données
    if not wait_for_mysql():
        sys.exit(1)

    # 3. Connexion à MySQL
    conn = pymysql.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=False
    )

    # Ordre strict d'insertion pour respecter les clés étrangères
    insertion_order = [
        "UTILISATEUR",
        "STRUCTURE_PARTENAIRE",
        "VEHICULE",
        "MODULE_FORMATION",
        "OFFRE_EMPLOI",
        "FORMATION",
        "DISPOSITIF_JEUNESSE",
        "RESSOURCE_NUMERIQUE",
        "SERVICE_PROXIMITE",
        "EVENEMENT_AGENDA",
        "ACTUALITE",
        "USAGER",
        "CHAUFFEUR",
        "FAVORI",
        "HISTORIQUE_DEMARCHE",
        "CANDIDATURE_EMPLOI",
        "PREINSCRIPTION_FORMATION",
        "PROFIL_JEUNE_CV",
        "RESERVATION_ESPACE",
        "DEMANDE_INTERVENTION",
        "PROJET_ENTREPRENEUR",
        "ACCOMPAGNEMENT_PROJET",
        "INSCRIPTION_EVENEMENT",
        "CONDUIRE",
        "SUIVRE",
        "BON_TRANSPORT",
        "TRAJET_RESERVATION"
    ]

    try:
        with conn.cursor() as cursor:
            # Désactivation temporaire des contraintes pour vitesse maximale
            cursor.execute("SET FOREIGN_KEY_CHECKS = 0;")
            cursor.execute("SET UNIQUE_CHECKS = 0;")

            total_all = 0
            for table in insertion_order:
                if table in data:
                    rows = data[table]
                    count = bulk_insert(cursor, table, rows)
                    total_all += count
                    print(f"  • {table.ljust(26)} : {count:,} lignes insérées")

            # Réactivation des contraintes
            cursor.execute("SET FOREIGN_KEY_CHECKS = 1;")
            cursor.execute("SET UNIQUE_CHECKS = 1;")
            conn.commit()

        elapsed = time.time() - start_time
        print("=" * 65)
        print(f"🎉 SUCCÈS : {total_all:,} enregistrements insérés en {elapsed:.2f} secondes !")
        print("=" * 65)

    except Exception as e:
        conn.rollback()
        print(f"❌ Erreur lors de l'insertion : {e}")
        sys.exit(1)
    finally:
        conn.close()

if __name__ == "__main__":
    main()
