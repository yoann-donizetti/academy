"""
Module eda.py
-------------
Ce module contient des fonctions utilitaires pour l'analyse exploratoire des données (EDA) dans le cadre de l'étude des systèmes éducatifs.

Fonctionnalités principales :
- Affichage des dimensions d'un DataFrame
- Suppression des doublons
- Suppression des colonnes avec trop de valeurs manquantes
- Comptage des modalités pour les variables catégorielles
- Analyse descriptive et graphique d'un indicateur
"""

import pandas as pd
import numpy as np
from matplotlib import pyplot as plt
import seaborn as sns
def fct_dimension_df(df: pd.DataFrame, nom=None) -> None:
    """
    Affiche les dimensions (nombre de lignes et de colonnes) d'un DataFrame.
    Optionnellement, affiche le nom du DataFrame si fourni.

    Paramètres
    ----------
    df : pd.DataFrame
        Le DataFrame à traiter.
    nom : str, optionnel
        Le nom du DataFrame (pour l'affichage).
    """
    n_lignes, n_colonnes = df.shape
    
    if nom is not None:
        print(f"Nom du DataFrame    : {nom}")
    print(f"Nombre de lignes    : {n_lignes}")
    print(f"Nombre de colonnes  : {n_colonnes}")

def fct_vider_doublon_df(df: pd.DataFrame, inplace: bool = True) -> pd.DataFrame:
    """
    Supprime les doublons d'un DataFrame et informe l'utilisateur du nombre de doublons trouvés.

    Paramètres
    ----------
    df : pd.DataFrame
        Le DataFrame à traiter.
    inplace : bool, optionnel (par défaut True)
        Si True, modifie le DataFrame en place. Si False, retourne une copie sans doublons.

    Retourne
    --------
    pd.DataFrame
        Le DataFrame sans doublons (modifié ou copié selon 'inplace').
    """
    nb_doublons = df.duplicated().sum()

    if nb_doublons > 0:
        print(f"\nIl y a {nb_doublons} doublon(s).\n")
    else:
        print("\nIl n'y a pas de doublons.\n")

    if inplace:
        df.drop_duplicates(inplace=True)
        return df
    else:
        return df.drop_duplicates()

def fct_suppression_col_vide(df: pd.DataFrame, seuil: float = 100, inplace: bool = True) -> pd.DataFrame:
    """
    Supprime les colonnes d'un DataFrame dont le pourcentage de valeurs manquantes
    est supérieur ou égal au seuil choisi. Affiche un diagnostic par tranches de 20 %.

    Paramètres
    ----------
    df : pd.DataFrame
        Le DataFrame à analyser.
    seuil : float, optionnel (par défaut 100)
        Pourcentage de valeurs manquantes à partir duquel une colonne est supprimée.
    inplace : bool, optionnel (par défaut True)
        Si True, modifie le DataFrame en place. Si False, retourne une copie sans les colonnes supprimées.

    Retourne
    --------
    pd.DataFrame
        Le DataFrame sans les colonnes supprimées (modifié ou copié selon 'inplace').
    """
    if len(df) == 0:
        print("\nLe DataFrame est vide, aucune analyse possible.\n")
        return df.copy() if not inplace else df
    
    # Calcul du pourcentage de valeurs manquantes par colonne
    tx_vide = (df.isnull().sum() / len(df) * 100).round(2)
    
    # Définition des tranches de 20 %
    bins = list(range(0, 121, 20))

    # Découpe la série `tx_vide` en intervalles définis par `bins`.
    # L'option right=False signifie que les bornes sont incluses à gauche et exclues à droite (ex. [0,20)).
    categories = pd.cut(tx_vide, bins=bins, right=False)
    
    print("\nRépartition des colonnes par tranches de 20% de valeurs manquantes :")
    for interval in categories.cat.categories:
        # `categories.cat.categories` contient la liste des intervalles (ex. [0,20), [20,40), ...).
        cols_in_range = tx_vide[categories == interval].index.tolist()
        if cols_in_range:
            print(f"{interval}: {len(cols_in_range)} colonnes")
            print(" ->", ", ".join(cols_in_range))
    
    # Colonnes à supprimer
    col_a_sup = tx_vide[tx_vide >= seuil].index
    
    if len(col_a_sup) > 0:
        print(f"\nNombre de colonnes à supprimer : {len(col_a_sup)}")
        print("Colonnes concernées :")
        print(tx_vide[col_a_sup], "\n")
        if inplace:
            df.drop(columns=col_a_sup, inplace=True)
            return df
        else:
            return df.drop(columns=col_a_sup)
    else:
        print("\nAucune colonne à supprimer selon le seuil choisi.")
        return df.copy() if not inplace else df

def fct_comptages_categoriels(df: pd.DataFrame, colonnes, top: int = 10):
    """
    Affiche les comptages des modalités pour les colonnes catégorielles spécifiées dans un DataFrame.

    Paramètres
    ----------
    df : pd.DataFrame
        Le DataFrame à analyser.
    colonnes : list
        Liste des colonnes à analyser (seules celles présentes dans le DataFrame seront traitées).
    top : int, optionnel (par défaut 10)
        Nombre de modalités les plus fréquentes à afficher pour chaque colonne.

    Notes
    -----
    - Utilise value_counts().head(top) pour afficher les modalités les plus fréquentes.
    - Si une colonne n'existe pas dans le DataFrame, elle est ignorée.
    - Utilise display() pour un rendu lisible en environnement Jupyter.
    """
    for col in colonnes:
        if col in df.columns:
            print(f"\n=== Comptage pour {col} ===")
            display(df[col].value_counts().head(top))

def analyser_indicateur(df, col, meta_df):
    """
    Analyse descriptive et graphique d'un indicateur numérique d'un DataFrame.

    Affiche les statistiques descriptives et la distribution (histogramme + KDE) de la colonne spécifiée.
    Utilise le DataFrame meta_df pour afficher le nom lisible de l'indicateur si disponible.

    Paramètres
    ----------
    df : pd.DataFrame
        Le DataFrame contenant les données à analyser.
    col : str
        Le nom de la colonne à analyser.
    meta_df : pd.DataFrame
        DataFrame contenant la correspondance code/nom des indicateurs (doit avoir les colonnes 'code' et 'nom').

    Retourne
    --------
    pd.Series
        Les statistiques descriptives arrondies de la colonne analysée.
    """
    # Récupérer le nom lisible
    nom_indicateur = meta_df.loc[meta_df["code"] == col, "nom"].values
    nom_affiche = nom_indicateur[0] if len(nom_indicateur) > 0 else col

    # Statistiques descriptives
    stats = df[col].describe()
    print(f"--- Analyse de {nom_affiche} ({col}) ---")
    print(stats.round(2))

    # Graphique amélioré en orange foncé
    plt.figure(figsize=(10, 6))
    sns.histplot(df[col], kde=True, color="#e65100", edgecolor="white", bins=30)

    # Titres et axes
    plt.title(f"Distribution de : {nom_affiche}", fontsize=14, fontweight="bold")
    plt.xlabel("Valeurs observées", fontsize=12)
    plt.ylabel("Fréquence", fontsize=12)

    # Grille et style
    plt.grid(True, linestyle="--", alpha=0.5)
    sns.despine()

    # Affichage
    plt.tight_layout()
    plt.show()

    return stats.round(2)