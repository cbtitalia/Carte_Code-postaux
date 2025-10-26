import os
import re
import csv

folder_path = r'D:\01_Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\gpx_TXT'
base_csv_path = r'D:\01_Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\Referentiel\base-officielle-des-codes-postaux.csv'
output_csv_path = r'D:\01_Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\codes_postaux_communes_extraits.csv'

# Index (CP -> [commune])
cp_to_commune = dict()
with open(base_csv_path, encoding='latin-1') as csvfile:
    reader = csv.DictReader(csvfile, delimiter=';')
    for row in reader:
        cp = row['Code_postal']
        commune = row['Nom_de_la_commune'].replace(';', ',')
        cp_to_commune.setdefault(cp, set()).add(commune)

def extract_postcodes_from_file(filepath):
    postcodes = set()
    pattern = re.compile(r'\b\d{5}\b')
    with open(filepath, encoding='utf-8', errors='ignore') as f:
        for line in f:
            found = pattern.findall(line)
            postcodes.update(found)
    return postcodes

results = set()

for filename in os.listdir(folder_path):
    if filename.lower().endswith(('.txt', '.gpx', '.csv')):
        file_path = os.path.join(folder_path, filename)
        postcodes = extract_postcodes_from_file(file_path)
        for cp in postcodes:
            communes_possible = cp_to_commune.get(cp, set())
            for commune in communes_possible:
                results.add((cp, commune))

# Export CSV unique (CP, Commune)
with open(output_csv_path, 'w', encoding='utf-8', newline='') as outfile:
    writer = csv.writer(outfile, delimiter=';')
    writer.writerow(['Code_postal', 'Nom_de_la_commune'])
    for cp, commune in sorted(results):
        writer.writerow([cp, commune])

print(f"Extraction terminée ! Liste des codes postaux et communes présents : {output_csv_path}")
