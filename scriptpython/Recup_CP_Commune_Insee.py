import os
import re
import csv
from collections import defaultdict

folder_path = r'D:\01_Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\gpx_TXT'
base_csv_path = r'D:\01_Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\Referentiel\base-officielle-des-codes-postaux.csv'

# Chargement de la base officielle (latin-1)
with open(base_csv_path, encoding='latin-1') as csvfile:
    reader = csv.DictReader(csvfile, delimiter=';')
    base_data = [row for row in reader]

# Dictionnaire CP -> infos officielles
cp_infos = defaultdict(list)
for row in base_data:
    cp = row['Code_postal']
    cp_infos[cp].append({
        'commune': row['Nom_de_la_commune'].replace(';', ','),
        'cp': row['Code_postal'],
        'insee': row['Code_commune_INSEE']
    })

def extract_postcodes_from_file(filepath):
    postcodes = set()
    pattern = re.compile(r'\b\d{5}\b')
    with open(filepath, encoding='utf-8', errors='ignore') as f:
        for line in f:
            found = pattern.findall(line)
            postcodes.update(found)
    return postcodes

# On agrège : le triplet clé pointe vers un set de fichiers d'origine
entries = defaultdict(set)

for filename in os.listdir(folder_path):
    if filename.lower().endswith(('.txt', '.gpx', '.csv')):
        file_path = os.path.join(folder_path, filename)
        postcodes = extract_postcodes_from_file(file_path)
        for cp in postcodes:
            for info in cp_infos.get(cp, []):
                key = (info['commune'], info['cp'], info['insee'])
                entries[key].add(filename)

# Sauvegarde : une seule ligne par triplet, avec tous les fichiers concaténés
output_csv_path = r'D:\01_Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\codes_postaux_resultats.csv'
with open(output_csv_path, 'w', encoding='utf-8', newline='') as outfile:
    writer = csv.writer(outfile, delimiter=';')
    writer.writerow(['Nom_de_la_commune', 'Code_postal', 'Code_commune_INSEE', 'Fichiers_origine'])
    for (commune, cp, insee), fichiers in sorted(entries.items()):
        writer.writerow([commune, cp, insee, ','.join(sorted(fichiers))])

print(f"Extraction terminée, doublons uniques par Commune/CP/INSEE, plusieurs fichiers listés si besoin ! Fichier généré : {output_csv_path}")
