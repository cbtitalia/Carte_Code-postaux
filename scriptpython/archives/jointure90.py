import pandas as pd
import geopandas as gpd

# Chemins des fichiers
csv_path = r"C:\Users\cbtit\Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\resultat_commune_codepostal_insee.csv"
geojson_path = r"C:\Users\cbtit\Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\communes-90-territoire-de-belfort.geojson"
output_path = r"C:\Users\cbtit\Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\90_communes_codepostal_rouge.geojson"

# 1. Lecture du CSV et suppression des doublons
df_csv = pd.read_csv(csv_path, dtype=str, sep=";")
df_csv = df_csv.drop_duplicates(subset="code_INSEE", keep="first")

# 2. Lecture du GeoJSON
gdf_geo = gpd.read_file(geojson_path)

# 3. Renommer le champ pour jointure INSEE
gdf_geo.rename(columns={'code': 'code_INSEE'}, inplace=True)
df_csv["code_INSEE"] = df_csv["code_INSEE"].astype(str)
gdf_geo["code_INSEE"] = gdf_geo["code_INSEE"].astype(str)

# 4. Jointure attributaire
gdf_join = gdf_geo.merge(df_csv, on="code_INSEE", how="left")

# 5. Diagnostic jointure
print(f"Nombre de communes (GeoJSON original): {len(gdf_geo)}")
print(f"Nombre de communes (après jointure)  : {len(gdf_join)}")
manquantes = gdf_join[gdf_join['Nom_de_la_commune'].isna()]
print(f"Nombre de communes sans correspondance CSV : {len(manquantes)}")
if not manquantes.empty:
    print("Communes non jointes (Territoire de Belfort):")
    print(manquantes[['code_INSEE', 'nom']])

# 6. Couleur rouge uniquement si le code postal est présent (champ fill)
gdf_join["fill"] = gdf_join["Code_postal"].apply(lambda x: "#FF0000" if pd.notna(x) else "")

# 7. Export GeoJSON pour Framacarte/uMap
gdf_join.to_file(output_path, driver="GeoJSON")
print("Export terminé : seules les communes avec code postal dans le CSV sont en rouge !")
