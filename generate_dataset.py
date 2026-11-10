#!/usr/bin/env python3
"""
==============================================================================
INGECO CONNECT — GÉNÉRATEUR DE DONNÉES DE TEST (100 000 INSERTIONS JSON)
==============================================================================
Génère un fichier JSON structuré contenant exactement 100 000 enregistrements
respectant l'intégrité référentielle des 22 tables de la base de données.
Territoire cible : Seine-Saint-Denis (93).
==============================================================================
"""

import json
import random
import time
from datetime import datetime, timedelta

# Configuration des volumes par table pour totaliser EXACTEMENT 100 000 lignes
TABLE_COUNTS = {
    "UTILISATEUR": 20000,
    "USAGER": 10000,
    "CHAUFFEUR": 1500,
    "STRUCTURE_PARTENAIRE": 100,
    "VEHICULE": 1000,
    "CONDUIRE": 1500,
    "MODULE_FORMATION": 20,
    "SUIVRE": 3000,
    "OFFRE_EMPLOI": 2500,
    "FORMATION": 150,
    "DISPOSITIF_JEUNESSE": 50,
    "RESSOURCE_NUMERIQUE": 100,
    "SERVICE_PROXIMITE": 20,
    "EVENEMENT_AGENDA": 300,
    "ACTUALITE": 60,
    "PROFIL_JEUNE_CV": 5000,
    "CANDIDATURE_EMPLOI": 12000,
    "PREINSCRIPTION_FORMATION": 5000,
    "RESERVATION_ESPACE": 5000,
    "DEMANDE_INTERVENTION": 8000,
    "PROJET_ENTREPRENEUR": 1500,
    "ACCOMPAGNEMENT_PROJET": 1200,
    "INSCRIPTION_EVENEMENT": 5000,
    "FAVORI": 6000,
    "BON_TRANSPORT": 3000,
    "TRAJET_RESERVATION": 5000,
    "HISTORIQUE_DEMARCHE": 3000
}

# Listes de référence pour données réalistes en Seine-Saint-Denis (93)
COMMUNES_93 = [
    "Saint-Denis", "Montreuil", "Aubervilliers", "Aulnay-sous-Bois", "Bobigny",
    "Pantin", "Bondy", "Épinay-sur-Seine", "Sevran", "Noisy-le-Grand",
    "Bagnolet", "Saint-Ouen-sur-Seine", "Drancy", "Le Blanc-Mesnil", "Rosny-sous-Bois",
    "Livry-Gargan", "Villepinte", "Noisy-le-Sec", "Gagny", "Stains"
]

PRENOMS = [
    "Karim", "Valérie", "Moussa", "Monique", "Youssef", "Fatou", "Sarah", "Lucas",
    "Inès", "Mehdi", "Camille", "Aminata", "Thomas", "Aïcha", "Sofiane", "Léa",
    "Ibrahima", "Chloé", "Bilal", "Manon", "Mohamed", "Julie", "Rayan", "Emma",
    "Ousmane", "Clara", "Yacine", "Pauline", "Hamza", "Amélie", "Khadija", "Antoine"
]

NOMS = [
    "Benali", "Mercier", "Traoré", "Dupont", "Diallo", "Koné", "Moreau", "Bernard",
    "Petit", "Lefebvre", "Kouassi", "Camara", "Benseghir", "Girard", "Fontaine",
    "Sow", "Leroy", "Roux", "Fournier", "Guerin", "Sylla", "Diakité", "Cissé",
    "Lambert", "Garnier", "Faure", "Chevalier", "Bousquet", "Masson", "Dumont"
]

METIERS_TITRES = [
    "Préparateur de commandes logistique", "Agent d'accueil et d'information",
    "Conseiller relation client numérique", "Chauffeur accompagnateur solidaire",
    "Électricien en rénovation écologique", "Agent d'entretien polyvalent",
    "Aide-soignant à domicile", "Développeur web junior", "Animateur jeunesse",
    "Assistant administratif", "Commis de cuisine solidaire", "Magasinier cariste CACES",
    "Technicien de maintenance", "Médiateur social de quartier", "Livreur à vélo cargo"
]

ENTREPRISES = [
    "LogiPlateforme 93", "ÉcoBTP Solidaire", "Maison de Quartier Territoriale",
    "Transport Inclusif IDF", "Seine Rénovation", "Services Proximité 93",
    "Tech Insertion Bobigny", "Grand Paris Logistique", "Aulnay Distribution",
    "Pantin Énergie", "Plaine Commune Solidarité", "Coopérative Artisanale 93"
]

SECTEURS = [
    "Logistique & Transport", "Numérique & Informatique", "Bâtiment & Écoconstruction",
    "Services à la personne", "Commerce & Restauration", "Animation & Social"
]

def random_date(start_year=2024, end_year=2026):
    start = datetime(start_year, 1, 1)
    end = datetime(end_year, 11, 1)
    delta = end - start
    random_days = random.randint(0, delta.days)
    random_seconds = random.randint(0, 86400)
    return (start + timedelta(days=random_days, seconds=random_seconds)).strftime("%Y-%m-%d %H:%M:%S")

def random_birthdate():
    start = datetime(1960, 1, 1)
    end = datetime(2008, 12, 31)
    delta = end - start
    return (start + timedelta(days=random.randint(0, delta.days))).strftime("%Y-%m-%d")

def generate_all_data():
    start_time = time.time()
    print("🚀 Démarrage de la génération des données INGECO CONNECT...")

    dataset = {}
    total_records = sum(TABLE_COUNTS.values())
    print(f"📊 Volume cible : {total_records:,} enregistrements répartis sur 27 tables.")

    # 1. UTILISATEUR (20 000)
    print("⏳ Génération de la table UTILISATEUR...")
    utilisateurs = []
    used_emails = set()
    for i in range(1, TABLE_COUNTS["UTILISATEUR"] + 1):
        prenom = random.choice(PRENOMS)
        nom = random.choice(NOMS)
        email = f"{prenom.lower()}.{nom.lower()}{i}@ingeco-test.fr"
        statut = random.choice(["jeune_insertion", "adulte_reconversion", "porteur_projet", "senior", "habitant"])
        type_profil = "chauffeur" if i > 18500 else "usager"
        
        utilisateurs.append({
            "id_utilisateur": i,
            "nom": nom,
            "prenom": prenom,
            "email": email,
            "mot_de_passe_hash": "$2y$10$hashedPasswordPlaceholderForSimulationOnly123456",
            "telephone": f"06{random.randint(10000000, 99999999)}",
            "date_naissance": random_birthdate(),
            "commune_residence": random.choice(COMMUNES_93),
            "statut": statut,
            "centres_interet": random.choice(SECTEURS),
            "type_profil": type_profil,
            "date_creation": random_date(2025, 2026)
        })
    dataset["UTILISATEUR"] = utilisateurs

    # 2. USAGER (10 000, liés aux utilisateurs 1 à 10000)
    print("⏳ Génération de la table USAGER...")
    usagers = []
    for i in range(1, TABLE_COUNTS["USAGER"] + 1):
        usagers.append({
            "id_usager": i,
            "statut_prioritaire": random.choice(["demandeur_emploi", "jeune_mission_locale", "beneficiaire_rsa", "senior_isole"]),
            "besoin_pmr": random.choice(["oui", "non", "non", "non"])
        })
    dataset["USAGER"] = usagers

    # 3. CHAUFFEUR (1 500, liés aux utilisateurs 18501 à 20000)
    print("⏳ Génération de la table CHAUFFEUR...")
    chauffeurs = []
    chauffeur_ids = list(range(18501, 18501 + TABLE_COUNTS["CHAUFFEUR"]))
    for cid in chauffeur_ids:
        chauffeurs.append({
            "id_chauffeur": cid,
            "num_permis": f"B-93-{random.randint(2015, 2024)}-{random.randint(1000, 9999)}",
            "num_carte_vtc": f"VTC-93-{random.randint(10000, 99999)}",
            "en_insertion": random.choice(["oui", "oui", "non"]),
            "statut_activite": random.choice(["disponible", "en_course", "hors_ligne"])
        })
    dataset["CHAUFFEUR"] = chauffeurs

    # 4. STRUCTURE_PARTENAIRE (100)
    print("⏳ Génération de la table STRUCTURE_PARTENAIRE...")
    structures = []
    types_struct = ["institution", "incubateur", "association", "reseau_accompagnement", "financeur_mobilite"]
    for i in range(1, TABLE_COUNTS["STRUCTURE_PARTENAIRE"] + 1):
        commune = random.choice(COMMUNES_93)
        structures.append({
            "id_structure": i,
            "nom_structure": f"{random.choice(['Mission Locale', 'Pôle Accompagnement', 'Incubateur Solidaire', 'Maison de l Emploi'])} de {commune}",
            "type_structure": random.choice(types_struct),
            "adresse": f"{random.randint(1, 150)} rue de Paris, 93000 {commune}",
            "telephone": f"0148{random.randint(100000, 999999)}",
            "email_contact": f"contact@partenaire{i}-93.org",
            "budget_solidaire": round(random.uniform(5000.0, 75000.0), 2)
        })
    dataset["STRUCTURE_PARTENAIRE"] = structures

    # 5. VEHICULE (1 000)
    print("⏳ Génération de la table VEHICULE...")
    vehicules = []
    modeles = [
        ("Renault", "Megane E-Tech", 4),
        ("Peugeot", "e-Rifter", 5),
        ("Toyota", "Yaris Hybride", 4),
        ("Citroën", "ë-Berlingo", 5),
        ("Nissan", "Leaf Électrique", 4)
    ]
    letters = "ABCDEFGHJKLMNPQRSTVWXYZ"
    for i in range(1, TABLE_COUNTS["VEHICULE"] + 1):
        brand, model, cap = random.choice(modeles)
        immat = f"{random.choice(letters)}{random.choice(letters)}-{random.randint(100, 999)}-{random.choice(letters)}{random.choice(letters)}"
        vehicules.append({
            "id_vehicule": i,
            "immatriculation": immat,
            "marque": brand,
            "modele": model,
            "capacite": cap,
            "adapte_pmr": random.choice(["oui", "non", "non"])
        })
    dataset["VEHICULE"] = vehicules

    # 6. CONDUIRE (1 500 affectations Chauffeur <-> Véhicule)
    print("⏳ Génération de la table CONDUIRE...")
    conduire = []
    for i, cid in enumerate(chauffeur_ids):
        vid = (i % TABLE_COUNTS["VEHICULE"]) + 1
        conduire.append({
            "id_chauffeur": cid,
            "id_vehicule": vid,
            "date_debut_affectation": "2026-01-01",
            "date_fin_affectation": None
        })
    dataset["CONDUIRE"] = conduire

    # 7. MODULE_FORMATION (20)
    print("⏳ Génération de la table MODULE_FORMATION...")
    modules = [
        "Sécurité routière & Prévention des risques", "Accueil et accompagnement des personnes à mobilité réduite (PMR)",
        "Éco-conduite et motorisations électriques", "Réglementation transport VTC et gestion d activité",
        "Gestion du stress et communication client", "Premiers secours civiques (PSC1) appliqués au transport",
        "Anglais appliqué à la mobilité urbaine", "Optimisation d itinéraires et outils de navigation 93",
        "Sensibilisation aux violences sexistes et harcèlement", "Gestion financière et facturation micro-entreprise"
    ]
    module_rows = []
    for i in range(1, TABLE_COUNTS["MODULE_FORMATION"] + 1):
        titre = modules[i - 1] if i <= len(modules) else f"Module Spécialisé #{i} — Perfectionnement"
        module_rows.append({
            "id_module": i,
            "titre": titre,
            "description": f"Objectif pédagogique : acquisition des compétences clés pour le module {titre}.",
            "duree_heures": random.choice([10, 15, 20, 35, 70])
        })
    dataset["MODULE_FORMATION"] = module_rows

    # 8. SUIVRE (3 000 validations modules par les chauffeurs)
    print("⏳ Génération de la table SUIVRE...")
    suivre = []
    used_suivre = set()
    for _ in range(TABLE_COUNTS["SUIVRE"]):
        cid = random.choice(chauffeur_ids)
        mid = random.randint(1, TABLE_COUNTS["MODULE_FORMATION"])
        pair = (cid, mid)
        if pair not in used_suivre:
            used_suivre.add(pair)
            suivre.append({
                "id_chauffeur": cid,
                "id_module": mid,
                "date_validation": "2026-05-15" if random.random() > 0.3 else None,
                "statut_obtention": random.choice(["valide", "valide", "en_cours"])
            })
    # Compléter si doublons
    idx = 1
    while len(suivre) < TABLE_COUNTS["SUIVRE"]:
        cid = chauffeur_ids[idx % len(chauffeur_ids)]
        mid = (idx % TABLE_COUNTS["MODULE_FORMATION"]) + 1
        pair = (cid, mid)
        if pair not in used_suivre:
            used_suivre.add(pair)
            suivre.append({
                "id_chauffeur": cid,
                "id_module": mid,
                "date_validation": "2026-06-01",
                "statut_obtention": "valide"
            })
        idx += 1
    dataset["SUIVRE"] = suivre

    # 9. OFFRE_EMPLOI (2 500)
    print("⏳ Génération de la table OFFRE_EMPLOI...")
    offres = []
    types_contrat = ["CDI", "CDD", "Alternance", "Stage", "Immersion PMSMP"]
    for i in range(1, TABLE_COUNTS["OFFRE_EMPLOI"] + 1):
        offres.append({
            "id_offre": i,
            "intitule_poste": random.choice(METIERS_TITRES),
            "description": "Poste en immersion ou recrutement direct au sein du département de la Seine-Saint-Denis. Accompagnement individualisé.",
            "salaire": random.choice(["1 250 € / mois", "1 850 € brut", "2 100 € brut", "Selon barème alternance", "SMIC horaire"]),
            "niveau_etude_requis": random.choice(["Sans diplôme", "CAP/BEP", "Bac", "Bac+2", "Tous profils"]),
            "type_contrat": random.choice(types_contrat),
            "localisation": f"{random.choice(COMMUNES_93)} (93)",
            "date_publication": "2026-10-15",
            "date_fermeture_candidature": "2026-12-31",
            "nom_entreprise": random.choice(ENTREPRISES),
            "contact_recruteur": f"recrutement@entreprise{i}.fr"
        })
    dataset["OFFRE_EMPLOI"] = offres

    # 10. FORMATION (150)
    print("⏳ Génération de la table FORMATION...")
    formations = []
    noms_formations = [
        "Maîtrise des Outils Numériques & IA", "Soft Skills & Prise de parole en public",
        "Titre Professionnel Conducteur VTC", "Remise à niveau Français Langue Étrangère (FLE)",
        "Bases de la comptabilité pour entrepreneurs", "Initiation au Code & Développement Web",
        "Agent de médiation et d information", "Techniques de logistique et magasinage CACES"
    ]
    for i in range(1, TABLE_COUNTS["FORMATION"] + 1):
        titre = noms_formations[i % len(noms_formations)]
        formations.append({
            "id_formation": i,
            "intitule_formation": f"{titre} - Session #{i}",
            "description": "Programme intensif axé sur la pratique et l'insertion dans l'emploi en Seine-Saint-Denis.",
            "prix": 0.00 if random.random() > 0.15 else 450.00,
            "localisation": f"{random.choice(COMMUNES_93)} (93)",
            "competences_developpees": "Autonomie, communication professionnelle, outils numériques",
            "nom_diplome": random.choice(["Titre Professionnel RNCP", "Certificat Pix", "Attestation INGECO"]),
            "duree": random.choice(["35h (2 semaines)", "70h (1 mois)", "140h (2 mois)", "210h (3 mois)"]),
            "pre_requis": "Motivation et assiduité"
        })
    dataset["FORMATION"] = formations

    # 11. DISPOSITIF_JEUNESSE (50)
    print("⏳ Génération de la table DISPOSITIF_JEUNESSE...")
    dispositifs = []
    aides_types = ["Aide au Permis de Conduire 93", "Pass Sport & Culture Jeunes", "Bourse Mobilité Internationale Erasmus+", "Aide au Premier Équipement Numérique", "Prime Insertion Jeunesse"]
    for i in range(1, TABLE_COUNTS["DISPOSITIF_JEUNESSE"] + 1):
        t = aides_types[i % len(aides_types)]
        dispositifs.append({
            "id_dispositif": i,
            "titre": f"{t} (Édition {i})",
            "type_dispositif": random.choice(["aide_permis", "bourse", "pass_culture", "aide_logement", "mobilite"]),
            "description": "Aide financière et accompagnement réservé aux jeunes de 16 à 25 ans résidant en Seine-Saint-Denis.",
            "criteres_eligibilite": "16-25 ans, justificatif de domicile dans le 93, projet professionnel validé",
            "lien_demande": f"https://seinesaintdenis.fr/aides/dispositif-{i}"
        })
    dataset["DISPOSITIF_JEUNESSE"] = dispositifs

    # 12. RESSOURCE_NUMERIQUE (100)
    print("⏳ Génération de la table RESSOURCE_NUMERIQUE...")
    ressources = []
    for i in range(1, TABLE_COUNTS["RESSOURCE_NUMERIQUE"] + 1):
        ressources.append({
            "id_ressource": i,
            "nom_ressource": f"Poste PC Informatique #{i} (Espace INGECO {random.choice(COMMUNES_93)})",
            "type_ressource": random.choice(["ordinateur_fixe", "pc_portable", "salle_reunion", "scanner_imprimante"]),
            "logiciels_disponibles": "Windows 11, LibreOffice, Navigateurs, Outils IA générative, Suite graphique",
            "est_disponible": random.choice([True, True, False])
        })
    dataset["RESSOURCE_NUMERIQUE"] = ressources

    # 13. SERVICE_PROXIMITE (20)
    print("⏳ Génération de la table SERVICE_PROXIMITE...")
    serv_types = [
        ("Ménage et entretien du logement", "domicile", 12.00),
        ("Aide aux courses et portage de charges", "courses", 10.00),
        ("Petits travaux de bricolage et réparations", "bricolage", 15.00),
        ("Jardinage léger et entretien d espaces extérieurs", "jardinage", 14.00),
        ("Assistance informatique de base à domicile", "numerique", 15.00)
    ]
    services = []
    for i in range(1, TABLE_COUNTS["SERVICE_PROXIMITE"] + 1):
        st = serv_types[i % len(serv_types)]
        services.append({
            "id_service": i,
            "intitule_service": f"{st[0]} #{i}",
            "description": "Intervention solidaire réalisée par des intervenants locaux qualifiés de Direct Dépann’Age.",
            "type_intervention": st[1],
            "tarif_indicatif": st[2]
        })
    dataset["SERVICE_PROXIMITE"] = services

    # 14. EVENEMENT_AGENDA (300)
    print("⏳ Génération de la table EVENEMENT_AGENDA...")
    evts = []
    types_evt = ["forum_emploi", "atelier_cv", "masterclass_entrepreneuriat", "reunion_information", "session_numerique"]
    for i in range(1, TABLE_COUNTS["EVENEMENT_AGENDA"] + 1):
        commune = random.choice(COMMUNES_93)
        evts.append({
            "id_evenement": i,
            "titre": f"{random.choice(['Job-Dating Logistique', 'Atelier CV Minute', 'Rencontre Entreprendre', 'Atelier IA & Emploi'])} #{i}",
            "description": f"Événement territorial ouvert aux habitants de Seine-Saint-Denis à {commune}.",
            "type_evenement": random.choice(types_evt),
            "date_debut": "2026-11-20 14:00:00",
            "date_fin": "2026-11-20 17:30:00",
            "lieu": f"Maison de Quartier, 93000 {commune}",
            "nb_places_max": random.randint(15, 60),
            "public_cible": random.choice(["jeunes", "adultes_insertion", "porteurs_projets", "tous"])
        })
    dataset["EVENEMENT_AGENDA"] = evts

    # 15. ACTUALITE (60)
    print("⏳ Génération de la table ACTUALITE...")
    actus = []
    for i in range(1, TABLE_COUNTS["ACTUALITE"] + 1):
        actus.append({
            "id_actualite": i,
            "titre": f"Actualité Territoriale #{i} : Déploiement des initiatives solidaires en Seine-Saint-Denis",
            "contenu": "Les acteurs locaux et INGECO TERRITOIRES renforcent leur mobilisation pour l'emploi, la formation et la mobilité.",
            "categorie": random.choice(["emploi", "formation", "jeunesse", "mobilite", "territoire"]),
            "image_url": f"https://images.unsplash.com/photo-1577495508048-b635879837f1?w=600&q=80",
            "date_publication": random_date(2025, 2026)
        })
    dataset["ACTUALITE"] = actus

    # 16. PROFIL_JEUNE_CV (5 000)
    print("⏳ Génération de la table PROFIL_JEUNE_CV...")
    cvs = []
    for i in range(1, TABLE_COUNTS["PROFIL_JEUNE_CV"] + 1):
        cvs.append({
            "id_cv": i,
            "id_utilisateur": i,
            "titre_profil": f"Candidat {random.choice(METIERS_TITRES)}",
            "resume_parcours": "Jeune dynamique et motivé, disponible immédiatement pour une alternance ou un contrat d'insertion.",
            "competences": "Travail en équipe, ponctualité, polyvalence, utilisation des outils informatiques",
            "langues": "Français (courant), Anglais (notions)",
            "permis_b": random.choice([True, False]),
            "interet_mobilite_internationale": random.choice([True, False]),
            "fichier_cv_url": f"/uploads/cv/cv_usager_{i}.pdf",
            "date_mise_a_jour": "2026-10-01 10:00:00"
        })
    dataset["PROFIL_JEUNE_CV"] = cvs

    # 17. CANDIDATURE_EMPLOI (12 000)
    print("⏳ Génération de la table CANDIDATURE_EMPLOI...")
    candidatures = []
    for i in range(1, TABLE_COUNTS["CANDIDATURE_EMPLOI"] + 1):
        uid = random.randint(1, TABLE_COUNTS["UTILISATEUR"])
        oid = random.randint(1, TABLE_COUNTS["OFFRE_EMPLOI"])
        candidatures.append({
            "id_candidature": i,
            "id_offre": oid,
            "id_utilisateur": uid,
            "date_candidature": random_date(2026, 2026),
            "message_motivation": "Madame, Monsieur, je vous soumets ma candidature pour cette offre qui correspond à mes compétences.",
            "cv_joint_url": f"/uploads/cv/cv_candidat_{uid}_offre_{oid}.pdf",
            "statut_candidature": random.choice(["envoyee", "en_revue", "entretien", "refusee", "acceptee"])
        })
    dataset["CANDIDATURE_EMPLOI"] = candidatures

    # 18. PREINSCRIPTION_FORMATION (5 000)
    print("⏳ Génération de la table PREINSCRIPTION_FORMATION...")
    preinscr = []
    for i in range(1, TABLE_COUNTS["PREINSCRIPTION_FORMATION"] + 1):
        preinscr.append({
            "id_preinscription": i,
            "id_formation": random.randint(1, TABLE_COUNTS["FORMATION"]),
            "id_utilisateur": random.randint(1, TABLE_COUNTS["UTILISATEUR"]),
            "date_demande": random_date(2026, 2026),
            "motivation": "Je souhaite acquérir de nouvelles compétences pour faciliter ma réinsertion professionnelle.",
            "statut_demande": random.choice(["en_attente", "contacte", "inscrit", "liste_attente"])
        })
    dataset["PREINSCRIPTION_FORMATION"] = preinscr

    # 19. RESERVATION_ESPACE (5 000)
    print("⏳ Génération de la table RESERVATION_ESPACE...")
    reservations = []
    creneaux = [("09:00:00", "11:00:00"), ("11:00:00", "13:00:00"), ("14:00:00", "16:00:00"), ("16:00:00", "18:00:00")]
    for i in range(1, TABLE_COUNTS["RESERVATION_ESPACE"] + 1):
        start_t, end_t = random.choice(creneaux)
        reservations.append({
            "id_reservation": i,
            "id_utilisateur": random.randint(1, TABLE_COUNTS["UTILISATEUR"]),
            "id_ressource": random.randint(1, TABLE_COUNTS["RESSOURCE_NUMERIQUE"]),
            "date_reservation": "2026-11-15",
            "heure_debut": start_t,
            "heure_fin": end_t,
            "motif_utilisation": random.choice(["Rédaction de CV", "Démarche France Travail", "Formation en ligne", "Télé-candidature"]),
            "statut_reservation": random.choice(["confirmee", "terminee", "annulee"])
        })
    dataset["RESERVATION_ESPACE"] = reservations

    # 20. DEMANDE_INTERVENTION (8 000)
    print("⏳ Génération de la table DEMANDE_INTERVENTION...")
    demandes_inter = []
    for i in range(1, TABLE_COUNTS["DEMANDE_INTERVENTION"] + 1):
        commune = random.choice(COMMUNES_93)
        demandes_inter.append({
            "id_demande": i,
            "id_service": random.randint(1, TABLE_COUNTS["SERVICE_PROXIMITE"]),
            "id_demandeur": random.randint(1, TABLE_COUNTS["UTILISATEUR"]),
            "id_intervenant": random.randint(1, 1000) if random.random() > 0.3 else None,
            "adresse_intervention": f"{random.randint(1, 120)} avenue de la République, 93000 {commune}",
            "code_postal": f"93{random.randint(100, 800)}",
            "date_souhaitee": "2026-11-20",
            "creneau_horaire": random.choice(["Matin (9h - 12h)", "Après-midi (14h - 17h)", "Fin de journée"]),
            "niveau_urgence": random.choice(["faible", "normal", "normal", "urgent"]),
            "modalite_acces": "Interphone, code 4892, 3ème étage",
            "statut_intervention": random.choice(["en_attente", "attribuee", "en_cours", "terminee"]),
            "note_evaluation": random.randint(3, 5) if random.random() > 0.5 else None,
            "avis_commentaire": "Intervention soignée et ponctuelle." if random.random() > 0.6 else None
        })
    dataset["DEMANDE_INTERVENTION"] = demandes_inter

    # 21. PROJET_ENTREPRENEUR (1 500)
    print("⏳ Génération de la table PROJET_ENTREPRENEUR...")
    projets = []
    noms_projets = ["Épicerie Vrac Solidaire", "Atelier Vélo Mobile 93", "Food-Truck Saveurs du Monde", "Services Numériques Solidaires", "Boutique d Éco-Artisanat"]
    for i in range(1, TABLE_COUNTS["PROJET_ENTREPRENEUR"] + 1):
        projets.append({
            "id_projet": i,
            "id_porteur": random.randint(1, TABLE_COUNTS["UTILISATEUR"]),
            "titre_projet": f"{random.choice(noms_projets)} #{i}",
            "description_activite": "Projet de création d entreprise locale visant à revitaliser le quartier et créer des emplois durables.",
            "secteur_activite": random.choice(["Commerce", "Services", "Artisanat", "Restauration", "Numérique"]),
            "stade_avancement": random.choice(["idee", "etude_marche", "business_plan", "immatriculation"]),
            "besoin_aide": "Accompagnement méthodologique et recherche de financements solidaires (Adie / microcrédit)",
            "date_depot": "2026-09-10"
        })
    dataset["PROJET_ENTREPRENEUR"] = projets

    # 22. ACCOMPAGNEMENT_PROJET (1 200)
    print("⏳ Génération de la table ACCOMPAGNEMENT_PROJET...")
    accomp = []
    for i in range(1, TABLE_COUNTS["ACCOMPAGNEMENT_PROJET"] + 1):
        accomp.append({
            "id_accompagnement": i,
            "id_projet": i,
            "id_structure": random.randint(1, TABLE_COUNTS["STRUCTURE_PARTENAIRE"]),
            "date_mise_en_relation": "2026-10-01",
            "nom_conseiller_referent": f"Conseiller {random.choice(NOMS)}",
            "statut_accompagnement": random.choice(["demande_envoyee", "en_cours", "cloture"])
        })
    dataset["ACCOMPAGNEMENT_PROJET"] = accomp

    # 23. INSCRIPTION_EVENEMENT (5 000)
    print("⏳ Génération de la table INSCRIPTION_EVENEMENT...")
    inscr_evts = []
    for i in range(1, TABLE_COUNTS["INSCRIPTION_EVENEMENT"] + 1):
        inscr_evts.append({
            "id_inscription": i,
            "id_evenement": random.randint(1, TABLE_COUNTS["EVENEMENT_AGENDA"]),
            "id_utilisateur": random.randint(1, TABLE_COUNTS["UTILISATEUR"]),
            "date_inscription": random_date(2026, 2026),
            "statut_inscription": random.choice(["confirmee", "present", "annulee"])
        })
    dataset["INSCRIPTION_EVENEMENT"] = inscr_evts

    # 24. FAVORI (6 000)
    print("⏳ Génération de la table FAVORI...")
    favoris = []
    for i in range(1, TABLE_COUNTS["FAVORI"] + 1):
        t_ent = random.choice(["emploi", "formation", "evenement"])
        id_ent = random.randint(1, 100)
        favoris.append({
            "id_favori": i,
            "id_utilisateur": random.randint(1, TABLE_COUNTS["UTILISATEUR"]),
            "type_entite": t_ent,
            "id_entite": id_ent,
            "date_ajout": random_date(2026, 2026)
        })
    dataset["FAVORI"] = favoris

    # 25. BON_TRANSPORT (3 000)
    print("⏳ Génération de la table BON_TRANSPORT...")
    bons = []
    for i in range(1, TABLE_COUNTS["BON_TRANSPORT"] + 1):
        bons.append({
            "id_bon": i,
            "code_bon": f"BON-93-{random.randint(100000, 999999)}",
            "montant_charge": round(random.choice([15.0, 25.0, 30.0, 50.0]), 2),
            "date_emission": "2026-10-01",
            "date_expiration": "2026-12-31",
            "statut": random.choice(["actif", "actif", "utilise"]),
            "id_structure": random.randint(1, TABLE_COUNTS["STRUCTURE_PARTENAIRE"]),
            "id_usager": random.randint(1, TABLE_COUNTS["USAGER"])
        })
    dataset["BON_TRANSPORT"] = bons

    # 26. TRAJET_RESERVATION (5 000)
    print("⏳ Génération de la table TRAJET_RESERVATION...")
    trajets = []
    for i in range(1, TABLE_COUNTS["TRAJET_RESERVATION"] + 1):
        c_dep = random.choice(COMMUNES_93)
        c_arr = random.choice(COMMUNES_93)
        tarif = round(random.uniform(8.0, 35.0), 2)
        has_bon = random.random() > 0.4
        trajets.append({
            "id_trajet": i,
            "canal_reservation": random.choice(["web", "telephone", "guichet"]),
            "adresse_depart": f"{random.randint(1, 99)} rue de Paris, 93000 {c_dep}",
            "adresse_arrivee": f"{random.randint(1, 99)} avenue de la Gare, 93000 {c_arr}",
            "date_heure_depart": random_date(2026, 2026),
            "statut_trajet": random.choice(["demande", "accepte", "en_cours", "termine", "annule"]),
            "tarif_total": tarif,
            "reste_a_charger_usager": 0.00 if has_bon else tarif,
            "note_evaluation": random.randint(4, 5) if random.random() > 0.5 else None,
            "id_usager": random.randint(1, TABLE_COUNTS["USAGER"]),
            "id_chauffeur": random.choice(chauffeur_ids) if random.random() > 0.2 else None,
            "id_bon": random.randint(1, TABLE_COUNTS["BON_TRANSPORT"]) if has_bon else None
        })
    dataset["TRAJET_RESERVATION"] = trajets

    # 27. HISTORIQUE_DEMARCHE (3 000)
    print("⏳ Génération de la table HISTORIQUE_DEMARCHE...")
    historiques = []
    demarche_types = ["candidature_emploi", "preinscription_formation", "demande_depannage", "reservation_espace", "orientation_projet"]
    for i in range(1, TABLE_COUNTS["HISTORIQUE_DEMARCHE"] + 1):
        historiques.append({
            "id_demarche": i,
            "id_utilisateur": random.randint(1, TABLE_COUNTS["UTILISATEUR"]),
            "type_demarche": random.choice(demarche_types),
            "reference_id": random.randint(1, 500),
            "statut_demarche": random.choice(["en_attente", "en_cours", "validee", "terminee"]),
            "date_mise_a_jour": random_date(2026, 2026)
        })
    dataset["HISTORIQUE_DEMARCHE"] = historiques

    # Écriture du fichier JSON
    output_filename = "donnees_ingeco_100k.json"
    print(f"\n💾 Sauvegarde dans '{output_filename}'...")
    with open(output_filename, "w", encoding="utf-8") as f:
        json.dump(dataset, f, ensure_ascii=False, indent=2)

    elapsed = time.time() - start_time
    print(f"✅ Génération terminée avec succès en {elapsed:.2f} secondes !")
    print("=" * 60)
    print("RÉCAPITULATIF DES LIGNES GÉNÉRÉES PAR TABLE :")
    print("=" * 60)
    grand_total = 0
    for tbl, rows in dataset.items():
        count = len(rows)
        grand_total += count
        print(f"  • {tbl.ljust(26)} : {count:,} lignes")
    print("-" * 60)
    print(f"  TOTAL GÉNÉRAL             : {grand_total:,} ENREGISTREMENTS")
    print("=" * 60)

if __name__ == "__main__":
    generate_all_data()
