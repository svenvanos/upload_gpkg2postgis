import subprocess

def upload_gpkg_to_postgis_ogr2ogr(gpkg_path, pg_connection_string, schema, layer_name=None, table_name=None):
    """
    Upload GeoPackage layers to PostGIS using ogr2ogr command-line.

    Parameters:
    - gpkg_path: path to the input .gpkg file
    - pg_connection_string: e.g., "host=localhost user=postgres password=mypass dbname=mydb port=5432"
    - schema: target schema name in PostGIS
    - layer_name: specific layer name from the GeoPackage to upload
    - table_name: target table name in PostGIS (default is same as layer name)
    """
    base_cmd = [
        "ogr2ogr",
        "-f", "PostgreSQL",
        f"PG:{pg_connection_string}",
        gpkg_path,
    ]

    if layer_name:
        # The layer name must appear after the gpkg_path (the datasource)
        base_cmd.append(layer_name)  

    base_cmd.extend([
        "-lco", f"SCHEMA={schema}",
        "-lco", "OVERWRITE=YES"
    ])

    if layer_name:
        base_cmd.extend([
            "-nln", table_name or layer_name,
            "-nlt", "PROMOTE_TO_MULTI",
            "-progress"
        ])

    print("Running command:", " ".join(base_cmd))
    result = subprocess.run(base_cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print("Error uploading layer:", result.stderr)
    else:
        print(f"Layer '{layer_name or 'default'}' uploaded successfully.")







# Example usage
if __name__ == "__main__":

    from local_secrets import HOST, USER, PASSWORD, DBNAME, PORT
    
    pg_conn = f"host={HOST} user={USER} password={PASSWORD} dbname={DBNAME} port={PORT}"
    data_path = r"C:\Users\sven.vanos\Documents\1. Temp\LDO\vg1.gpkg"
    upload_gpkg_to_postgis_ogr2ogr(data_path, pg_conn, "public") #, layer_name="mylayer", table_name="mypostgrestable")
    # upload_gpkg_to_postgis_ogr2ogr(data_path, pg_conn, "public", layer_name="mylayer", table_name="mypostgrestable")


