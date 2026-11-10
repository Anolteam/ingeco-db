-- ==============================================================================
-- BASE DE DONNÉES : INGECO CONNECT (Plateforme Multiservices Seine-Saint-Denis)
-- SCRIPT DE CRÉATION ET D'INITIALISATION COMPLET (DDL + DML)
-- Compatible : MySQL 5.7+ / MySQL 8.0+ / MariaDB 10.3+ / phpMyAdmin
-- Encodage : UTF-8 (utf8mb4)
-- ==============================================================================

-- 1. Configuration initiale et désactivation temporaire des clés étrangères
SET FOREIGN_KEY_CHECKS = 0;
SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+01:00";

-- 2. Création de la base de données (si souhaité)
CREATE DATABASE IF NOT EXISTS `ingeco_connect` 
DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE `ingeco_connect`;


-- ==============================================================================
-- 3. SUPPRESSION PRÉALABLE DES TABLES EXISTANTES (Ordre inverse des dépendances)
-- ==============================================================================
DROP TABLE IF EXISTS `TRAJET_RESERVATION`;
DROP TABLE IF EXISTS `BON_TRANSPORT`;
DROP TABLE IF EXISTS `SUIVRE`;
DROP TABLE IF EXISTS `CONDUIRE`;
DROP TABLE IF EXISTS `INSCRIPTION_EVENEMENT`;
DROP TABLE IF EXISTS `ACCOMPAGNEMENT_PROJET`;
DROP TABLE IF EXISTS `PROJET_ENTREPRENEUR`;
DROP TABLE IF EXISTS `DEMANDE_INTERVENTION`;
DROP TABLE IF EXISTS `RESERVATION_ESPACE`;
DROP TABLE IF EXISTS `PROFIL_JEUNE_CV`;
DROP TABLE IF EXISTS `PREINSCRIPTION_FORMATION`;
DROP TABLE IF EXISTS `CANDIDATURE_EMPLOI`;
DROP TABLE IF EXISTS `HISTORIQUE_DEMARCHE`;
DROP TABLE IF EXISTS `FAVORI`;
DROP TABLE IF EXISTS `CHAUFFEUR`;
DROP TABLE IF EXISTS `USAGER`;
DROP TABLE IF EXISTS `ACTUALITE`;
DROP TABLE IF EXISTS `EVENEMENT_AGENDA`;
DROP TABLE IF EXISTS `SERVICE_PROXIMITE`;
DROP TABLE IF EXISTS `RESSOURCE_NUMERIQUE`;
DROP TABLE IF EXISTS `DISPOSITIF_JEUNESSE`;
DROP TABLE IF EXISTS `FORMATION`;
DROP TABLE IF EXISTS `OFFRE_EMPLOI`;
DROP TABLE IF EXISTS `MODULE_FORMATION`;
DROP TABLE IF EXISTS `VEHICULE`;
DROP TABLE IF EXISTS `STRUCTURE_PARTENAIRE`;
DROP TABLE IF EXISTS `UTILISATEUR`;


-- ==============================================================================
-- 4. CRÉATION DES TABLES INDÉPENDANTES (Parents de premier niveau)
-- ==============================================================================

-- Table centralisée de tous les utilisateurs (Socle transverse & Espace 1)
CREATE TABLE `UTILISATEUR` (
  `id_utilisateur` INT AUTO_INCREMENT PRIMARY KEY,
  `nom` VARCHAR(100) NOT NULL,
  `prenom` VARCHAR(100) NOT NULL,
  `email` VARCHAR(191) NOT NULL UNIQUE,
  `mot_de_passe_hash` VARCHAR(255) NOT NULL,
  `telephone` VARCHAR(20),
  `date_naissance` DATE,
  `commune_residence` VARCHAR(100),
  `statut` VARCHAR(50) DEFAULT 'habitant',
  `centres_interet` TEXT,
  `type_profil` VARCHAR(30) DEFAULT 'usager',
  `date_creation` DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Structures partenaires (Financeurs mobilité, incubateurs entrepreneuriat, etc.)
CREATE TABLE `STRUCTURE_PARTENAIRE` (
  `id_structure` INT AUTO_INCREMENT PRIMARY KEY,
  `nom_structure` VARCHAR(150) NOT NULL,
  `type_structure` VARCHAR(100) NOT NULL,
  `adresse` VARCHAR(255),
  `telephone` VARCHAR(20),
  `email_contact` VARCHAR(191),
  `budget_solidaire` DECIMAL(12,2) DEFAULT 0.00
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Véhicules affectés aux trajets de mobilité solidaire (Espace 9)
CREATE TABLE `VEHICULE` (
  `id_vehicule` INT AUTO_INCREMENT PRIMARY KEY,
  `immatriculation` VARCHAR(50) NOT NULL UNIQUE,
  `marque` VARCHAR(50) NOT NULL,
  `modele` VARCHAR(50) NOT NULL,
  `capacite` INT NOT NULL DEFAULT 4,
  `adapte_pmr` VARCHAR(10) DEFAULT 'non'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Modules de formation pour chauffeurs en insertion (Schéma Uber Espace 9)
CREATE TABLE `MODULE_FORMATION` (
  `id_module` INT AUTO_INCREMENT PRIMARY KEY,
  `titre` VARCHAR(150) NOT NULL,
  `description` TEXT,
  `duree_heures` INT NOT NULL DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Offres d'emploi, stages et immersions PMSMP (Espace 2)
CREATE TABLE `OFFRE_EMPLOI` (
  `id_offre` INT AUTO_INCREMENT PRIMARY KEY,
  `intitule_poste` VARCHAR(150) NOT NULL,
  `description` TEXT NOT NULL,
  `salaire` VARCHAR(100),
  `niveau_etude_requis` VARCHAR(100),
  `type_contrat` VARCHAR(50) NOT NULL,
  `localisation` VARCHAR(150) NOT NULL,
  `date_publication` DATE DEFAULT (CURRENT_DATE),
  `date_fermeture_candidature` DATE,
  `nom_entreprise` VARCHAR(150) NOT NULL,
  `contact_recruteur` VARCHAR(150)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Catalogue des formations qualifiantes et soft skills (Espace 3)
CREATE TABLE `FORMATION` (
  `id_formation` INT AUTO_INCREMENT PRIMARY KEY,
  `intitule_formation` VARCHAR(150) NOT NULL,
  `description` TEXT NOT NULL,
  `prix` DECIMAL(10,2) DEFAULT 0.00,
  `localisation` VARCHAR(150) NOT NULL,
  `competences_developpees` TEXT,
  `nom_diplome` VARCHAR(150),
  `duree` VARCHAR(50),
  `pre_requis` TEXT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Dispositifs et aides pour les 16-25 ans (Espace 4 : HUB JEUNESSE)
CREATE TABLE `DISPOSITIF_JEUNESSE` (
  `id_dispositif` INT AUTO_INCREMENT PRIMARY KEY,
  `titre` VARCHAR(150) NOT NULL,
  `type_dispositif` VARCHAR(100) NOT NULL,
  `description` TEXT,
  `criteres_eligibilite` TEXT,
  `lien_demande` VARCHAR(255)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Ressources et matériels informatiques en libre accès / coworking (Espace 5)
CREATE TABLE `RESSOURCE_NUMERIQUE` (
  `id_ressource` INT AUTO_INCREMENT PRIMARY KEY,
  `nom_ressource` VARCHAR(100) NOT NULL,
  `type_ressource` VARCHAR(50) NOT NULL,
  `logiciels_disponibles` TEXT,
  `est_disponible` BOOLEAN DEFAULT TRUE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Catalogue des prestations de proximité Direct Dépann'Age (Espace 6)
CREATE TABLE `SERVICE_PROXIMITE` (
  `id_service` INT AUTO_INCREMENT PRIMARY KEY,
  `intitule_service` VARCHAR(150) NOT NULL,
  `description` TEXT,
  `type_intervention` VARCHAR(100),
  `tarif_indicatif` DECIMAL(10,2) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Événements, ateliers et masterclasses du territoire (Espace 8)
CREATE TABLE `EVENEMENT_AGENDA` (
  `id_evenement` INT AUTO_INCREMENT PRIMARY KEY,
  `titre` VARCHAR(150) NOT NULL,
  `description` TEXT,
  `type_evenement` VARCHAR(50) NOT NULL,
  `date_debut` DATETIME NOT NULL,
  `date_fin` DATETIME,
  `lieu` VARCHAR(255) NOT NULL,
  `nb_places_max` INT DEFAULT 20,
  `public_cible` VARCHAR(100)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Articles et actualités territoriales (Espace 8)
CREATE TABLE `ACTUALITE` (
  `id_actualite` INT AUTO_INCREMENT PRIMARY KEY,
  `titre` VARCHAR(200) NOT NULL,
  `contenu` TEXT NOT NULL,
  `categorie` VARCHAR(50) DEFAULT 'general',
  `image_url` VARCHAR(255),
  `date_publication` DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;


-- ==============================================================================
-- 5. SPÉCIALISATIONS D'UTILISATEUR & TABLES DÉPENDANTES
-- ==============================================================================

-- Usager spécifique transport / mobilité (Héritage UTILISATEUR)
CREATE TABLE `USAGER` (
  `id_usager` INT PRIMARY KEY,
  `statut_prioritaire` VARCHAR(100) DEFAULT 'standard',
  `besoin_pmr` VARCHAR(100) DEFAULT 'non',
  CONSTRAINT `fk_usager_user` FOREIGN KEY (`id_usager`) REFERENCES `UTILISATEUR`(`id_utilisateur`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Chauffeur professionnel en insertion (Héritage UTILISATEUR)
CREATE TABLE `CHAUFFEUR` (
  `id_chauffeur` INT PRIMARY KEY,
  `num_permis` VARCHAR(100) NOT NULL,
  `num_carte_vtc` VARCHAR(100) NOT NULL,
  `en_insertion` VARCHAR(50) DEFAULT 'oui',
  `statut_activite` VARCHAR(50) DEFAULT 'disponible',
  CONSTRAINT `fk_chauffeur_user` FOREIGN KEY (`id_chauffeur`) REFERENCES `UTILISATEUR`(`id_utilisateur`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Favoris usager (Espace 1 : Emploi, Formations, Événements)
CREATE TABLE `FAVORI` (
  `id_favori` INT AUTO_INCREMENT PRIMARY KEY,
  `id_utilisateur` INT NOT NULL,
  `type_entite` VARCHAR(30) NOT NULL,
  `id_entite` INT NOT NULL,
  `date_ajout` DATETIME DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT `fk_favori_user` FOREIGN KEY (`id_utilisateur`) REFERENCES `UTILISATEUR`(`id_utilisateur`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Historique centralisé de toutes les démarches de l'usager (Espace 1)
CREATE TABLE `HISTORIQUE_DEMARCHE` (
  `id_demarche` INT AUTO_INCREMENT PRIMARY KEY,
  `id_utilisateur` INT NOT NULL,
  `type_demarche` VARCHAR(50) NOT NULL,
  `reference_id` INT,
  `statut_demarche` VARCHAR(50) NOT NULL,
  `date_mise_a_jour` DATETIME DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT `fk_demarche_user` FOREIGN KEY (`id_utilisateur`) REFERENCES `UTILISATEUR`(`id_utilisateur`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Candidatures aux offres d'emploi avec CV joint (Espace 2)
CREATE TABLE `CANDIDATURE_EMPLOI` (
  `id_candidature` INT AUTO_INCREMENT PRIMARY KEY,
  `id_offre` INT NOT NULL,
  `id_utilisateur` INT NOT NULL,
  `date_candidature` DATETIME DEFAULT CURRENT_TIMESTAMP,
  `message_motivation` TEXT,
  `cv_joint_url` VARCHAR(255),
  `statut_candidature` VARCHAR(50) DEFAULT 'envoyee',
  CONSTRAINT `fk_cand_offre` FOREIGN KEY (`id_offre`) REFERENCES `OFFRE_EMPLOI`(`id_offre`) ON DELETE CASCADE,
  CONSTRAINT `fk_cand_user` FOREIGN KEY (`id_utilisateur`) REFERENCES `UTILISATEUR`(`id_utilisateur`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Préinscriptions aux formations (Espace 3)
CREATE TABLE `PREINSCRIPTION_FORMATION` (
  `id_preinscription` INT AUTO_INCREMENT PRIMARY KEY,
  `id_formation` INT NOT NULL,
  `id_utilisateur` INT NOT NULL,
  `date_demande` DATETIME DEFAULT CURRENT_TIMESTAMP,
  `motivation` TEXT,
  `statut_demande` VARCHAR(50) DEFAULT 'en_attente',
  CONSTRAINT `fk_preinscr_form` FOREIGN KEY (`id_formation`) REFERENCES `FORMATION`(`id_formation`) ON DELETE CASCADE,
  CONSTRAINT `fk_preinscr_user` FOREIGN KEY (`id_utilisateur`) REFERENCES `UTILISATEUR`(`id_utilisateur`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Profil CV numérique des jeunes (Espace 4 : HUB JEUNESSE)
CREATE TABLE `PROFIL_JEUNE_CV` (
  `id_cv` INT AUTO_INCREMENT PRIMARY KEY,
  `id_utilisateur` INT NOT NULL UNIQUE,
  `titre_profil` VARCHAR(150),
  `resume_parcours` TEXT,
  `competences` TEXT,
  `langues` VARCHAR(255),
  `permis_b` BOOLEAN DEFAULT FALSE,
  `interet_mobilite_internationale` BOOLEAN DEFAULT FALSE,
  `fichier_cv_url` VARCHAR(255),
  `date_mise_a_jour` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  CONSTRAINT `fk_cv_user` FOREIGN KEY (`id_utilisateur`) REFERENCES `UTILISATEUR`(`id_utilisateur`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Réservations de postes PC / espaces de coworking (Espace 5)
CREATE TABLE `RESERVATION_ESPACE` (
  `id_reservation` INT AUTO_INCREMENT PRIMARY KEY,
  `id_utilisateur` INT NOT NULL,
  `id_ressource` INT NOT NULL,
  `date_reservation` DATE NOT NULL,
  `heure_debut` TIME NOT NULL,
  `heure_fin` TIME NOT NULL,
  `motif_utilisation` VARCHAR(255),
  `statut_reservation` VARCHAR(50) DEFAULT 'confirmee',
  CONSTRAINT `fk_res_user` FOREIGN KEY (`id_utilisateur`) REFERENCES `UTILISATEUR`(`id_utilisateur`) ON DELETE CASCADE,
  CONSTRAINT `fk_res_ressource` FOREIGN KEY (`id_ressource`) REFERENCES `RESSOURCE_NUMERIQUE`(`id_ressource`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Demandes d'interventions à domicile Direct Dépann'Age (Espace 6)
CREATE TABLE `DEMANDE_INTERVENTION` (
  `id_demande` INT AUTO_INCREMENT PRIMARY KEY,
  `id_service` INT NOT NULL,
  `id_demandeur` INT NOT NULL,
  `id_intervenant` INT,
  `adresse_intervention` VARCHAR(255) NOT NULL,
  `code_postal` VARCHAR(10) NOT NULL,
  `date_souhaitee` DATE NOT NULL,
  `creneau_horaire` VARCHAR(100),
  `niveau_urgence` VARCHAR(50) DEFAULT 'normal',
  `modalite_acces` TEXT,
  `statut_intervention` VARCHAR(50) DEFAULT 'en_attente',
  `note_evaluation` INT,
  `avis_commentaire` TEXT,
  CONSTRAINT `fk_demande_service` FOREIGN KEY (`id_service`) REFERENCES `SERVICE_PROXIMITE`(`id_service`) ON DELETE CASCADE,
  CONSTRAINT `fk_demande_demandeur` FOREIGN KEY (`id_demandeur`) REFERENCES `UTILISATEUR`(`id_utilisateur`) ON DELETE CASCADE,
  CONSTRAINT `fk_demande_intervenant` FOREIGN KEY (`id_intervenant`) REFERENCES `UTILISATEUR`(`id_utilisateur`) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Projets de création d'entreprise (Espace 7 : Entrepreneuriat)
CREATE TABLE `PROJET_ENTREPRENEUR` (
  `id_projet` INT AUTO_INCREMENT PRIMARY KEY,
  `id_porteur` INT NOT NULL,
  `titre_projet` VARCHAR(150) NOT NULL,
  `description_activite` TEXT,
  `secteur_activite` VARCHAR(100) NOT NULL,
  `stade_avancement` VARCHAR(50) DEFAULT 'idee',
  `besoin_aide` TEXT,
  `date_depot` DATE DEFAULT (CURRENT_DATE),
  CONSTRAINT `fk_projet_porteur` FOREIGN KEY (`id_porteur`) REFERENCES `UTILISATEUR`(`id_utilisateur`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Orientations des projets vers les structures d'accompagnement (Espace 7)
CREATE TABLE `ACCOMPAGNEMENT_PROJET` (
  `id_accompagnement` INT AUTO_INCREMENT PRIMARY KEY,
  `id_projet` INT NOT NULL,
  `id_structure` INT NOT NULL,
  `date_mise_en_relation` DATE DEFAULT (CURRENT_DATE),
  `nom_conseiller_referent` VARCHAR(150),
  `statut_accompagnement` VARCHAR(50) DEFAULT 'demande_envoyee',
  CONSTRAINT `fk_accomp_projet` FOREIGN KEY (`id_projet`) REFERENCES `PROJET_ENTREPRENEUR`(`id_projet`) ON DELETE CASCADE,
  CONSTRAINT `fk_accomp_structure` FOREIGN KEY (`id_structure`) REFERENCES `STRUCTURE_PARTENAIRE`(`id_structure`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Inscriptions aux événements territoriaux (Espace 8)
CREATE TABLE `INSCRIPTION_EVENEMENT` (
  `id_inscription` INT AUTO_INCREMENT PRIMARY KEY,
  `id_evenement` INT NOT NULL,
  `id_utilisateur` INT NOT NULL,
  `date_inscription` DATETIME DEFAULT CURRENT_TIMESTAMP,
  `statut_inscription` VARCHAR(50) DEFAULT 'confirmee',
  CONSTRAINT `fk_inscr_evt` FOREIGN KEY (`id_evenement`) REFERENCES `EVENEMENT_AGENDA`(`id_evenement`) ON DELETE CASCADE,
  CONSTRAINT `fk_inscr_user` FOREIGN KEY (`id_utilisateur`) REFERENCES `UTILISATEUR`(`id_utilisateur`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Affectation des véhicules aux chauffeurs (Espace 9 : Mobilité)
CREATE TABLE `CONDUIRE` (
  `id_chauffeur` INT NOT NULL,
  `id_vehicule` INT NOT NULL,
  `date_debut_affectation` DATE NOT NULL,
  `date_fin_affectation` DATE,
  PRIMARY KEY (`id_chauffeur`, `id_vehicule`),
  CONSTRAINT `fk_conduire_chauffeur` FOREIGN KEY (`id_chauffeur`) REFERENCES `CHAUFFEUR`(`id_chauffeur`) ON DELETE CASCADE,
  CONSTRAINT `fk_conduire_vehicule` FOREIGN KEY (`id_vehicule`) REFERENCES `VEHICULE`(`id_vehicule`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Modules de formation validés par les chauffeurs (Espace 9 : Mobilité)
CREATE TABLE `SUIVRE` (
  `id_chauffeur` INT NOT NULL,
  `id_module` INT NOT NULL,
  `date_validation` DATE,
  `statut_obtention` VARCHAR(100) DEFAULT 'en_cours',
  PRIMARY KEY (`id_chauffeur`, `id_module`),
  CONSTRAINT `fk_suivre_chauffeur` FOREIGN KEY (`id_chauffeur`) REFERENCES `CHAUFFEUR`(`id_chauffeur`) ON DELETE CASCADE,
  CONSTRAINT `fk_suivre_module` FOREIGN KEY (`id_module`) REFERENCES `MODULE_FORMATION`(`id_module`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Bons de prise en charge financière du transport solidaire (Espace 9)
CREATE TABLE `BON_TRANSPORT` (
  `id_bon` INT AUTO_INCREMENT PRIMARY KEY,
  `code_bon` VARCHAR(50) NOT NULL UNIQUE,
  `montant_charge` DECIMAL(10,2) NOT NULL,
  `date_emission` DATE NOT NULL,
  `date_expiration` DATE NOT NULL,
  `statut` VARCHAR(50) DEFAULT 'actif',
  `id_structure` INT NOT NULL,
  `id_usager` INT NOT NULL,
  CONSTRAINT `fk_bon_structure` FOREIGN KEY (`id_structure`) REFERENCES `STRUCTURE_PARTENAIRE`(`id_structure`) ON DELETE CASCADE,
  CONSTRAINT `fk_bon_usager` FOREIGN KEY (`id_usager`) REFERENCES `USAGER`(`id_usager`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Réservations et suivi des courses solidaires (Espace 9)
CREATE TABLE `TRAJET_RESERVATION` (
  `id_trajet` INT AUTO_INCREMENT PRIMARY KEY,
  `canal_reservation` VARCHAR(50) DEFAULT 'web',
  `adresse_depart` VARCHAR(255) NOT NULL,
  `adresse_arrivee` VARCHAR(255) NOT NULL,
  `date_heure_depart` DATETIME NOT NULL,
  `statut_trajet` VARCHAR(50) DEFAULT 'demande',
  `tarif_total` DECIMAL(10,2) NOT NULL,
  `reste_a_charger_usager` DECIMAL(10,2) DEFAULT 0.00,
  `note_evaluation` INT,
  `id_usager` INT NOT NULL,
  `id_chauffeur` INT,
  `id_bon` INT,
  CONSTRAINT `fk_trajet_usager` FOREIGN KEY (`id_usager`) REFERENCES `USAGER`(`id_usager`) ON DELETE CASCADE,
  CONSTRAINT `fk_trajet_chauffeur` FOREIGN KEY (`id_chauffeur`) REFERENCES `CHAUFFEUR`(`id_chauffeur`) ON DELETE SET NULL,
  CONSTRAINT `fk_trajet_bon` FOREIGN KEY (`id_bon`) REFERENCES `BON_TRANSPORT`(`id_bon`) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 6. Réactivation des contrôles de clés étrangères et validation
SET FOREIGN_KEY_CHECKS = 1;
COMMIT;

-- ==============================================================================
-- FIN DU SCRIPT SQL INGECO CONNECT — STRUCTURE DDL DES 22 TABLES (SANS DONNÉES)
-- ==============================================================================

