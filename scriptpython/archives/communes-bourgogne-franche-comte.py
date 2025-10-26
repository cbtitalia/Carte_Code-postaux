import pandas as pd
import geopandas as gpd

# Chemins des fichiers
csv_path = r"D:\01_Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\test_CP_INSEE\extract_CP_commune_INSEE.csv"
geojson_path = r"D:\01_Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\Referentiel\Carte_polygone\communes-bourgogne-franche-comte.geojson"
output_path = r"D:\01_Documents\013_Doc_Stan\Perso\10_Velo\_Python_Garmin\Carte_Code-postaux\Referentiel\Carte_GARMIN_coloree\Garmin-communes-bourgogne-franche-comte.geojson"

# 1. Lecture du CSV nettoyé
df_csv = pd.read_csv(csv_path, dtype=str, sep=";")
df_csv = df_csv.drop_duplicates(subset="Code_commune_INSEE", keep="first")

# 2. Lecture du GeoJSON
gdf_geo = gpd.read_file(geojson_path)

# 3. Renommer le champ pour jointure INSEE
gdf_geo.rename(columns={'code': 'Code_commune_INSEE'}, inplace=True)
df_csv["Code_commune_INSEE"] = df_csv["Code_commune_INSEE"].astype(str)
gdf_geo["Code_commune_INSEE"] = gdf_geo["Code_commune_INSEE"].astype(str)

# 4. Jointure attributaire avec le code INSEE
gdf_join = gdf_geo.merge(df_csv, on="Code_commune_INSEE", how="left")

# 5. Diagnostic jointure
print(f"Nombre de communes (GeoJSON original): {len(gdf_geo)}")
print(f"Nombre de communes (après jointure)  : {len(gdf_join)}")
manquantes = gdf_join[gdf_join['Commune'].isna()]
print(f"Nombre de communes sans correspondance CSV : {len(manquantes)}")
if not manquantes.empty:
    print("Communes non jointes (ex : Territoire de Belfort ou autres) :")
    print(manquantes[['Code_commune_INSEE', 'nom']])

# 6. Couleur rouge uniquement si la commune est dans le CSV (champ fill)
gdf_join["fill"] = gdf_join["Commune"].apply(lambda x: "#FF0000" if pd.notna(x) else "")

# 7. Export GeoJSON pour Framacarte/uMap
gdf_join.to_file(output_path, driver="GeoJSON")
print("Export terminé : seules les communes présentes dans le CSV d'extraction sont en rouge !")
