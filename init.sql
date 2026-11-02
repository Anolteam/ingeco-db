CREATE TABLE UTILISATEUR(
   id_utilisateur INT AUTO_INCREMENT,
   nom VARCHAR(50),
   prenom VARCHAR(50),
   email VARCHAR(100),
   telephone VARCHAR(20),
   type_profil VARCHAR(30),
   date_creation DATE,
   PRIMARY KEY(id_utilisateur)
);

CREATE TABLE USAGER(
   id_usager INT,
   statut_prioritaire BOOLEAN,
   besoin_pmr BOOLEAN,
   PRIMARY KEY(id_usager),
   FOREIGN KEY(id_usager) REFERENCES UTILISATEUR(id_utilisateur)
);

CREATE TABLE CHAUFFEUR(
   id_chauffeur INT,
   num_permis VARCHAR(50),
   num_carte_vtc VARCHAR(50),
   en_insertion BOOLEAN,
   statut_activite VARCHAR(30),
   PRIMARY KEY(id_chauffeur),
   FOREIGN KEY(id_chauffeur) REFERENCES UTILISATEUR(id_utilisateur)
);

CREATE TABLE STRUCTURE_PARTENAIRE(
   id_structure INT AUTO_INCREMENT,
   nom_structure VARCHAR(100),
   type_structure VARCHAR(50),
   adresse VARCHAR(255),
   budget_solidaire DECIMAL(10,2),
   PRIMARY KEY(id_structure)
);

CREATE TABLE BON_TRANSPORT(
   id_bon INT AUTO_INCREMENT,
   code_bon VARCHAR(50),
   montant_charge DECIMAL(10,2),
   date_emission DATE,
   date_expiration DATE,
   statut VARCHAR(30),
   id_structure INT NOT NULL,
   id_usager INT NOT NULL,
   PRIMARY KEY(id_bon),
   FOREIGN KEY(id_structure) REFERENCES STRUCTURE_PARTENAIRE(id_structure),
   FOREIGN KEY(id_usager) REFERENCES USAGER(id_usager)
);

CREATE TABLE VEHICULE(
   id_vehicule INT AUTO_INCREMENT,
   immatriculation VARCHAR(20),
   marque VARCHAR(50),
   modele VARCHAR(50),
   capacite INT,
   adapte_pmr BOOLEAN,
   PRIMARY KEY(id_vehicule)
);

CREATE TABLE MODULE_FORMATION(
   id_module INT AUTO_INCREMENT,
   titre VARCHAR(100),
   description TEXT,
   duree_heures INT,
   PRIMARY KEY(id_module)
);

CREATE TABLE TRAJET_RESERVATION(
   id_trajet INT AUTO_INCREMENT,
   canal_reservation VARCHAR(30),
   adresse_depart VARCHAR(255),
   adresse_arrivee VARCHAR(255),
   date_heure_depart DATETIME,
   statut_trajet VARCHAR(30),
   tarif_total DECIMAL(10,2),
   reste_a_charger_usager DECIMAL(10,2),
   note_evaluation INT,
   id_usager INT NOT NULL,
   id_chauffeur INT,
   id_bon INT,
   PRIMARY KEY(id_trajet),
   FOREIGN KEY(id_usager) REFERENCES USAGER(id_usager),
   FOREIGN KEY(id_chauffeur) REFERENCES CHAUFFEUR(id_chauffeur),
   FOREIGN KEY(id_bon) REFERENCES BON_TRANSPORT(id_bon)
);

CREATE TABLE CONDUIRE(
   id_chauffeur INT,
   id_vehicule INT,
   PRIMARY KEY(id_chauffeur, id_vehicule),
   FOREIGN KEY(id_chauffeur) REFERENCES CHAUFFEUR(id_chauffeur),
   FOREIGN KEY(id_vehicule) REFERENCES VEHICULE(id_vehicule)
);

CREATE TABLE SUIVRE(
   id_chauffeur INT,
   id_module INT,
   date_validation DATE,
   statut_obtention VARCHAR(30),
   PRIMARY KEY(id_chauffeur, id_module),
   FOREIGN KEY(id_chauffeur) REFERENCES CHAUFFEUR(id_chauffeur),
   FOREIGN KEY(id_module) REFERENCES MODULE_FORMATION(id_module)
);