# ==============================================================================
# INGECO CONNECT — DOCKERFILE PYTHON AUTOMATISÉ
# ==============================================================================
FROM python:3.11-slim

LABEL maintainer="INGECO TERRITOIRES — SAE Commune"
LABEL description="Conteneur Python exécutant automatiquement la génération et l'injection des 100k données"

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    DB_HOST=db \
    DB_PORT=3306 \
    DB_USER=ingeco_user \
    DB_PASSWORD=ingeco_secret \
    DB_NAME=ingeco_connect

WORKDIR /app

# Installation directe de pymysql et cryptography sans dépendances superflues
RUN pip install --no-cache-dir pymysql cryptography

# Copie des fichiers SQL et des 2 scripts Python dans l'image
COPY schema_ingeco_connect.sql /app/schema_ingeco_connect.sql
COPY generate_dataset.py /app/generate_dataset.py
COPY load_dataset.py /app/load_dataset.py

# Commande par défaut : exécute automatiquement les 2 scripts l'un après l'autre
CMD ["sh", "-c", "echo ÉTAPE 1/2 : Génération du dataset JSON (100 000 enregistrements)...' && python3 generate_dataset.py && echo ÉTAPE 2/2 : Injection dans la base MariaDB/MySQL...' && python3 load_dataset.py && echo 'TERMINÉ : Les 2 scripts ont été exécutés avec succès !'"]
