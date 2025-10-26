import csv

input_file = r"C:\Users\cbtit\Documents\013_Doc_Stan\Perso\10_Velo\Carte_Code-postaux\codes_postaux_resultats.csv"
output_file = r"C:\Users\cbtit\Documents\013_Doc_Stan\Perso\10_Velo\Carte_Code-postaux\output_commune_txt.csv"

results = []

with open(input_file, encoding='utf-8') as infile:
    reader = csv.reader(infile)
    for row in reader:
        if not row:  # ignorer les lignes vides
            continue
        nom_commune = row[0]
        code_postal = row[1] if len(row) > 1 else ""
        nb_txt = sum('txt' in cell.lower() for cell in row)
        results.append([nom_commune, code_postal, nb_txt])

with open(output_file, 'w', newline='', encoding='utf-8') as outfile:
    writer = csv.writer(outfile)
    writer.writerow(['Nom Commune', 'Code Postal', 'Nombre de txt'])
    writer.writerows(results)

print("Analyse terminée. Résultat dans output_commune_txt.csv")
