from upload_gpkg2postgis import upload_gpkg_to_postgis_ogr2ogr
from local_secrets import HOST, USER, PASSWORD, DBNAME, PORT
import pandas as pd
import time
import os

script_dir = os.path.dirname(os.path.abspath(__file__))

excel_path = os.path.join(
        script_dir,
        "upload_data_test.xlsx"
    )

# Read single sheet (first/default sheet)
df = pd.read_excel(excel_path)
print(df)

pg_conn = f"host={HOST} user={USER} password={PASSWORD} dbname={DBNAME} port={PORT}"

schema = "ror3"

t_start = time.time()
for index, row in df.iterrows():
    t_row_start = time.time()

    file_path = os.path.join(
        script_dir,
        "files",
        row['Kaart'],
        row['Naam (bestand)'] + ".gpkg"
    )
    table_name = row["Naam (geoserver)"]
    layer_name = row["Naam (bestand)"]

    upload_gpkg_to_postgis_ogr2ogr(file_path, pg_conn, schema, layer_name=layer_name, table_name=table_name)
    
    t_row_end = time.time()

    print(f"total time: {t_row_end - t_start:.2f} seconds \tuploading {layer_name} to {schema} took \t{(t_row_end - t_row_start):.2f} seconds")





# data_path = r"C:\Users\sven.vanos\Documents\1. Temp\LDO\vg1.gpkg"
# upload_gpkg_to_postgis_ogr2ogr(data_path, pg_conn, "public") #, layer_name="mylayer", table_name="mypostgrestable")
# upload_gpkg_to_postgis_ogr2ogr(data_path, pg_conn, "public", layer_name="mylayer", table_name="mypostgrestable")


