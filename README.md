# Analysez les données de systèmes éducatifs

## Objectif

Ce projet vise à évaluer le potentiel d’implantation d’une entreprise sur de nouveaux marchés internationaux, en identifiant les pays présentant des conditions favorables au développement de l’activité, à partir de données éducatives issues de la Banque Mondiale.

## Jeu de données

Les données utilisées proviennent du site de la Banque Mondiale.  
Lien de téléchargement : [Banque Mondiale - Données sur l’éducation](https://databankfiles.worldbank.org/public/ddpext_download/EDU/EdStatsData.zip)

Placez les fichiers extraits dans le dossier `data/raw/` du projet.

## Structure du projet

- `notebook/Analyser_les_données_de_système_éducatif.ipynb` : Notebook principal contenant toute l’analyse.
- `src/eda.py` : Fonctions utilitaires pour l’exploration et le nettoyage des données.
- `data/raw/` : Contient les fichiers de données brutes (EdStatsData.csv, EdStatsCountry.csv, EdStatsSeries.csv, pays_onu.csv, etc.)

## Installation

1. Installez Python 3.10 ou supérieur.
2. Installez Poetry (gestionnaire de dépendances) :
   ```bash
   pip install poetry
   ```
3. Installez les dépendances du projet avec Poetry :
   ```bash
   poetry install
   ```
   Cela installera automatiquement toutes les librairies définies dans le fichier `pyproject.toml`.
   
## Dépendances principales

- pandas
- numpy
- matplotlib
- seaborn

## Reproduire l’analyse

1. Téléchargez et placez les fichiers de données dans `data/raw/`.
2. Ouvrez le notebook `notebook/Analyser_les_données_de_système_éducatif.ipynb` dans Jupyter ou VS Code.
3. Exécutez les cellules dans l’ordre pour reproduire l’analyse, du nettoyage des données jusqu’au scoring final des pays.

## Étapes principales de l’analyse

- Import et exploration des jeux de données
- Nettoyage : suppression des doublons, colonnes vides, filtrage des pays et indicateurs pertinents
- Sélection des indicateurs éducatifs les plus fiables et comparables
- Construction d’un score global par pays basé sur les indicateurs retenus
- Classement des pays selon leur potentiel éducatif

