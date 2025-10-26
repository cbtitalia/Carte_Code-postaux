import csv

csv_file = r'D:\01_Documents\013_Doc_Stan\Perso\10_Velo\Carte_Code-postaux\test_CP_INSEE\extract_CP_communes.csv'
supp_file = r'D:\01_Documents\013_Doc_Stan\Perso\10_Velo\Carte_Code-postaux\test_CP_INSEE\extract_CP_communes_aSUPP.txt'
output_file = r'D:\01_Documents\013_Doc_Stan\Perso\10_Velo\Carte_Code-postaux\test_CP_INSEE\extract_CP_communes_filtre.csv'

# Variables pour le rapport
total_lines = 0
removed_lines = []
kept_lines = 0

# Charger les lignes à supprimer
with open(supp_file, encoding='utf-8') as f:
    lines_to_remove = set(line.strip() for line in f if line.strip())

print(f"Lignes à supprimer trouvées dans {supp_file}: {len(lines_to_remove)}")
print("Contenu du fichier à supprimer:")
for line in sorted(lines_to_remove):
    print(f"  - {line}")
print()

# Lire le CSV et filtrer
with open(csv_file, newline='', encoding='utf-8') as infile, \
     open(output_file, 'w', newline='', encoding='utf-8') as outfile:
    
    reader = csv.reader(infile)
    writer = csv.writer(outfile)
    
    for row in reader:
        total_lines += 1
        row_str = ",".join(cell.strip() for cell in row)
        
        if row_str in lines_to_remove:
            removed_lines.append(row_str)
        else:
            writer.writerow(row)
            kept_lines += 1

# Afficher le rapport
print("=" * 60)
print("RAPPORT DE SUPPRESSION")
print("=" * 60)
print(f"Total de lignes dans le fichier original: {total_lines}")
print(f"Lignes conservées: {kept_lines}")
print(f"Lignes supprimées: {len(removed_lines)}")
print()

if removed_lines:
    print("LIGNES SUPPRIMÉES:")
    for i, line in enumerate(removed_lines, 1):
        print(f"{i:2d}. {line}")
else:
    print("AUCUNE LIGNE SUPPRIMÉE - Aucune correspondance trouvée")

print()
print(f"Fichier filtré sauvegardé sous: {output_file}")
