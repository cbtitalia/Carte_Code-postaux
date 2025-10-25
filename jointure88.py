import pandas as pd
import geopandas as gpd

# Chemins des fichiers
csv_path = r"C:\Users\cbtit\Documents\013_Doc_Stan\Perso\10_Velo\Carte_Code-postaux\resultat_commune_codepostal_insee.csv"
geojson_path = r"C:\Users\cbtit\Documents\013_Doc_Stan\Perso\10_Velo\Carte_Code-postaux\communes-90-territoire-de-belfort.geojson"
output_path = r"C:\Users\cbtit\Documents\013_Doc_Stan\Perso\10_Velo\Carte_Code-postaux\90_communes_join_jaune.geojson"

# 1. Lecture du CSV et suppression des doublons sur code_INSEE
df_csv = pd.read_csv(csv_path, dtype=str, sep=";")
df_csv = df_csv.drop_duplicates(subset="code_INSEE", keep="first")

# 2. Lecture du GeoJSON
gdf_geo = gpd.read_file(geojson_path)

# 3. Renommer la colonne 'code' du GeoJSON pour la jointure
gdf_geo.rename(columns={'code': 'code_INSEE'}, inplace=True)
df_csv["code_INSEE"] = df_csv["code_INSEE"].astype(str)
gdf_geo["code_INSEE"] = gdf_geo["code_INSEE"].astype(str)

# 4. Jointure
gdf_join = gdf_geo.merge(df_csv, on="code_INSEE", how="left")

# 5. Vérification
print(f"Nombre de communes (GeoJSON original): {len(gdf_geo)}")
print(f"Nombre de communes (après jointure)   : {len(gdf_join)}")
manquantes = gdf_join[gdf_join['Nom_de_la_commune'].isna()]
print(f"Nombre de communes sans correspondance CSV : {len(manquantes)}")
if not manquantes.empty:
    print("Communes non jointes (Territoire de Belfort):")
    print(manquantes[['code_INSEE', 'nom']])  # Affiche code INSEE et nom du GeoJSON

# 6. Ajout couleur jaune
gdf_join["color"] = "#FFFF00"

# 7. Sauvegarde du GeoJSON final
gdf_join.to_file(output_path, driver="GeoJSON")
print("Jointure, vérification, couleur : OK ! Fichier créé :", output_path)
