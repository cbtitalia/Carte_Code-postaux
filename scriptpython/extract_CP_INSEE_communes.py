import pandas as pd
import unidecode
import os

# Définition des chemins primaires (D:) et de secours (C:)
paths = {
    'source': [
        r"D:\01_Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\test_CP_INSEE\extract_CP_communes.csv",
        r"C:\Users\cbtit\Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\test_CP_INSEE\extract_CP_communes.csv"
    ],
    'base': [
        r"D:\01_Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\Referentiel\base-officielle-des-codes-postaux.csv",
        r"C:\Users\cbtit\Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\Referentiel\base-officielle-des-codes-postaux.csv"
    ],
    'output': [
        r"D:\01_Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\test_CP_INSEE\extract_CP_commune_INSEE.csv",
        r"C:\Users\cbtit\Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\test_CP_INSEE\extract_CP_commune_INSEE.csv"
    ],
    'error': [
        r"D:\01_Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\Referentiel\extract_CP_commune_INSEE_erreurs.csv",
        r"C:\Users\cbtit\Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\Referentiel\extract_CP_commune_INSEE_erreurs.csv"
    ]
}

# Fonction de sélection automatique du chemin existant
def select_existing(paths_list):
    for p in paths_list:
        if os.path.exists(os.path.dirname(p)):
            return p
    return paths_list[-1]

# Sélection automatique des bons chemins
f_source = select_existing(paths['source'])
f_base = select_existing(paths['base'])
f_output = select_existing(paths['output'])
f_error = select_existing(paths['error'])

print(f"Fichier source sélectionné : {f_source}")
print(f"Fichier base sélectionné : {f_base}")
print(f"Fichier sortie sélectionné : {f_output}")

# Fonction de normalisation
def normalize(txt):
    txt = str(txt)
    txt = unidecode.unidecode(txt)
    txt = txt.replace("-", " ")
    txt = txt.replace("'", " ")
    txt = txt.replace("’", " ")
    txt = txt.upper().strip()
    txt = " ".join(txt.split())
    return txt

# Lecture des données
df_source = pd.read_csv(f_source, delimiter=";")
df_base = pd.read_csv(f_base, delimiter=";")

# Normalisation des colonnes
df_source['CodePostal'] = df_source['CodePostal'].astype(str)
df_base['CodePostal'] = df_base['CodePostal'].astype(str)
df_source['commune_norm'] = df_source['Commune'].apply(normalize)
df_base['commune_norm'] = df_base['Nom_de_la_commune'].apply(normalize)

# Correspondance CP + commune
results = []
for _, row in df_source.iterrows():
    cp = row['CodePostal']
    commune_src = row['Commune']
    norm_src = row['commune_norm']
    base_cp = df_base[df_base['CodePostal'] == cp]
    found = base_cp[base_cp['commune_norm'].str.contains(norm_src, na=False)]
    code_insee = found.iloc[0]['Code_commune_INSEE'] if not found.empty else ''
    results.append({'CodePostal': cp, 'Commune': commune_src, 'Code_commune_INSEE': code_insee})

# Sauvegarde du résultat complet
df_out = pd.DataFrame(results)
df_out.to_csv(f_output, sep=";", index=False, encoding="utf-8")
print(f"Extraction terminée : {len(df_out)} lignes exportées dans {f_output}")

# Diagnostics
print("\nCodes postaux à 4 chiffres :")
cp4 = df_out[df_out['CodePostal'].str.len() == 4]
print(cp4 if not cp4.empty else "Aucun code postal à 4 chiffres.")

print("\nLignes sans code INSEE :")
no_insee = df_out[df_out['Code_commune_INSEE'] == '']
print(no_insee if not no_insee.empty else "Toutes les lignes ont un code INSEE.")

# Export des erreurs
errors = df_out[(df_out['CodePostal'].str.len() != 5) | (df_out['Code_commune_INSEE'] == '')]
errors.to_csv(f_error, sep=";", index=False, encoding="utf-8")
print(f"\nFichier d'erreurs exporté : {f_error}")

# Export du fichier propre
df_clean = df_out.drop(errors.index)
df_clean.to_csv(f_output, sep=";", index=False, encoding="utf-8")
print(f"\nFichier final nettoyé exporté : {f_output}")
