import csv

liste_path = r'C:\Users\cbtit\Documents\013_Doc_Stan\Perso\10_Velo\Carte_Code-postaux\ma_liste_communes.txt'
base_csv_path = r'C:\Users\cbtit\Documents\013_Doc_Stan\Perso\10_Velo\Carte_Code-postaux\base-officielle-des-codes-postaux.csv'
output_insee_path = r'C:\Users\cbtit\Documents\013_Doc_Stan\Perso\10_Velo\Carte_Code-postaux\code_insee_extrait_communes.txt'

# Charge la liste des communes
with open(liste_path, encoding='utf-8') as f:
    communes = {line.strip().upper() for line in f if line.strip()}

# Parcours la base officielle pour extraire les INSEE correspondant
insee_trouves = set()
with open(base_csv_path, encoding='latin-1') as csvfile:
    reader = csv.DictReader(csvfile, delimiter=';')
    for row in reader:
        commune_officielle = row['Nom_de_la_commune'].replace(';', ',').strip().upper()
        if commune_officielle in communes:
            insee_trouves.add(row['Code_commune_INSEE'])

# Sauvegarde la liste unique des codes INSEE
with open(output_insee_path, 'w', encoding='utf-8') as out:
    for insee in sorted(insee_trouves):
        out.write(insee + '\n')

print(f"Codes INSEE extraits pour toutes les communes présentes dans ta liste : {output_insee_path}")
