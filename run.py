from upload_gpkg2postgis import upload_gpkg_to_postgis_ogr2ogr
from local_secrets import HOST, USER, PASSWORD, DBNAME, PORT
import pandas as pd
import time
import os

script_dir = os.path.dirname(os.path.abspath(__file__))

excel_path = os.path.join(
        script_dir,
        "upload_data_template.xlsx"
    )

df = pd.read_excel(excel_path)
print(df.head())

pg_conn = f"host={HOST} user={USER} password={PASSWORD} dbname={DBNAME} port={PORT}"

schema = "schema-name"

t_start = time.time()
for index, row in df.iterrows():
    t_row_start = time.time()

    file_path = os.path.join(
        script_dir,
        "files_to_import",
        row['Folder'],
        row['Bestand'] + ".gpkg"
    )
    table_name = row["Tabel"]
    layer_name = row["Bestand"]

    upload_gpkg_to_postgis_ogr2ogr(file_path, pg_conn, schema, layer_name=layer_name, table_name=table_name)
    
    t_row_end = time.time()

    print(f"total time: {t_row_end - t_start:.2f} seconds \tuploading {layer_name} to {schema} took \t{(t_row_end - t_row_start):.2f} seconds")