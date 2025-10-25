import os
import re
import csv
import pandas as pd

folder_path = r'D:\01_Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\gpx_TXT\2025_64_Cyclo_sclerose.txt'
base_csv_path = r'D:\01_Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\base-officielle-des-codes-postaux.csv'
output_csv_path = r'D:\01_Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\codes_postaux_communes_insee.csv'

# 1. Extraction des couples (cp, commune)
results = set()
def extract_postcodes_from_file(filepath):
    postcodes = set()
    pattern = re.compile(r'\b\d{5}\b')
    with open(filepath, encoding='utf-8', errors='ignore') as f:
        for line in f:
            found = pattern.findall(line)
            postcodes.update(found)
    return postcodes

for filename in os.listdir(folder_path):
    if filename.lower().endswith(('.txt', '.gpx', '.csv')):
        file_path = os.path.join(folder_path, filename)
        postcodes = extract_postcodes_from_file(file_path)
        # La commune n’est pas dans le contenu, donc on les sort toutes pour chaque cp (clef large)
        # Option A : on laisse, option B : demander nom fiche ou contenu pour ciblage
        for cp in postcodes:
            results.add(cp)  # On garde juste le code postal ici

# 2. Chargement base officielle et jointure
df_base = pd.read_csv(base_csv_path, sep=';', dtype=str, encoding='latin-1')

# Pour toutes les communes de la base officielle où le code postal détecté apparaît
extraits = df_base[df_base['Code_postal'].isin(results)][['Code_postal', 'Nom_de_la_commune', 'Code_commune_INSEE']]
extraits = extraits.drop_duplicates()

# 3. Export du résultat
extraits.to_csv(output_csv_path, sep=';', encoding='utf-8', index=False)
print(f"Toutes les correspondances (code postal, commune, INSEE) présentes dans tes fichiers sont listées dans : {output_csv_path}")
