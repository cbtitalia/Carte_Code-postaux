import re
import os
import csv
from glob import glob

# Définition des chemins primaires et de secours
primary_input = r"D:\01_Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\gpx_TXT"
backup_input = r"C:\Users\cbtit\Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\gpx_TXT"

primary_output = r"D:\01_Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\test_CP_INSEE"
backup_output = r"C:\Users\cbtit\Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\test_CP_INSEE"

# Sélection automatique du chemin disponible
input_dir = primary_input if os.path.exists(primary_input) else backup_input
output_dir = primary_output if os.path.exists(primary_output) else backup_output

print(f"Chemin d'entrée sélectionné : {input_dir}")
print(f"Chemin de sortie sélectionné : {output_dir}")

# Fichier de sortie
output_file = os.path.join(output_dir, "extract_CP_communes.csv")

pattern = re.compile(r"-\s*([A-Za-zÀ-ÿ'’\-\s]+)\s*\((\d{5})\)")
os.makedirs(output_dir, exist_ok=True)

results_set = set()

# Lister tous les fichiers .txt du répertoire
input_files = glob(os.path.join(input_dir, "*.txt"))

for input_file in input_files:
    # Décodage automatique utf-8 puis latin1 si besoin
    try:
        with open(input_file, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except UnicodeDecodeError:
        with open(input_file, "r", encoding="latin-1") as f:
            lines = f.readlines()

    for line in lines:
        match = pattern.search(line)
        if match:
            commune = match.group(1).strip()
            cp = match.group(2)
            commune = commune.encode("latin1").decode("utf-8") if "Ã" in commune else commune
            if len(cp) == 5 and cp.isdigit():
                results_set.add((cp, commune))

# Tri et écriture CSV
results = sorted(results_set)

with open(output_file, "w", encoding="utf-8", newline='') as csvfile:
    writer = csv.writer(csvfile, delimiter=";")
    writer.writerow(["CodePostal", "Commune"])
    writer.writerows(results)

print(f"{len(results)} lignes extraites de {len(input_files)} fichiers. Fichier sauvegardé dans {output_file}")
