import json
import os

def convert_geojson_to_kml(input_file):
    if not os.path.exists(input_file):
        print(f"Error: No se encuentra el archivo {input_file}")
        return

    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    kml_name = input_file.replace('.geojson', '.kml')
    
    kml_content = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<kml xmlns="http://www.opengis.net/kml/2.2">',
        '  <Document>',
        '    <name>Recorrido AGROSAVIA</name>'
    ]

    for feature in data['features']:
        geom = feature['geometry']
        props = feature['properties']
        
        if geom['type'] == 'LineString':
            coords = " ".join([f"{c[0]},{c[1]},0" for c in geom['coordinates']])
            kml_content.append('    <Placemark>')
            kml_content.append(f'      <name>{props.get("name", "Recorrido")}</name>')
            kml_content.append('      <LineString><coordinates>' + coords + '</coordinates></LineString>')
            kml_content.append('    </Placemark>')
            
        elif geom['type'] == 'Point':
            c = geom['coordinates']
            kml_content.append('    <Placemark>')
            kml_content.append(f'      <name>POI {props.get("id", "")}</name>')
            kml_content.append(f'      <description>{props.get("comentario", "")}</description>')
            kml_content.append(f'      <Point><coordinates>{c[0]},{c[1]},0</coordinates></Point>')
            kml_content.append('    </Placemark>')

    kml_content.append('  </Document>')
    kml_content.append('</kml>')

    with open(kml_name, 'w', encoding='utf-8') as f:
        f.write("\n".join(kml_content))
    
    print(f"Éxito: Archivo KML generado en {kml_name}")

if __name__ == "__main__":
    # Ejemplo de uso: buscar el .geojson más reciente en la carpeta
    files = [f for f in os.listdir('.') if f.endswith('.geojson')]
    if files:
        files.sort(key=os.path.getmtime)
        convert_geojson_to_kml(files[-1])
    else:
        print("No se encontraron archivos .geojson para convertir.")
