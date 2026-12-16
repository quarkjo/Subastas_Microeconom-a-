# Descarga de documentos publicos prioritarios para M2.
# Ejecutar desde la raiz del proyecto. Requiere pandas y requests.
from pathlib import Path
import ast
import csv
import zipfile
import requests
import pandas as pd

SELECCION = {'CO1.REQ.1587255': [69604690, 69604688, 72121525, 99369777], 'CO1.REQ.3107393': [202042640, 202042639, 211157370, 211721660, 218773425], 'CO1.REQ.3208831': [210707289, 210707270, 218454032, 218454026], 'CO1.REQ.3263056': [214841904, 214841898, 221948006, 225639611, 259529698], 'CO1.REQ.10539792': [811598460, 811598459, 830933260, 830969823]}
indice = pd.read_csv("datos/M2_documentos_revision.csv").drop_duplicates("id_documento")
indice = indice.set_index("id_documento")
carpeta = Path("datos/M2_documentos_prioritarios")
carpeta.mkdir(parents=True, exist_ok=True)
resultados = []

def es_pdf(ruta):
    if not ruta.is_file():
        return False
    with ruta.open("rb") as f:
        return b"%PDF-" in f.read(1024)

with requests.Session() as sesion:
    for proceso, ids in SELECCION.items():
        for id_doc in ids:
            fila = indice.loc[id_doc]
            url = ast.literal_eval(fila["url_descarga_documento"])["url"]
            ruta = carpeta / f"{proceso}_{id_doc}.pdf"
            estado = "Pendiente"
            error = ""
            try:
                if not es_pdf(ruta):
                    r = sesion.get(url, timeout=(15, 60))
                    r.raise_for_status()
                    if b"%PDF-" not in r.content[:1024]:
                        raise ValueError("El servidor no devolvio un PDF (posible CAPTCHA o restriccion)")
                    ruta.write_bytes(r.content)
                estado = "Descargado"
            except (requests.RequestException, ValueError, OSError) as exc:
                estado = "No descargado"
                error = str(exc)
            resultados.append({
                "id_del_proceso": proceso,
                "id_documento": id_doc,
                "nombre_original": fila["nombre_archivo"],
                "url": url,
                "archivo": ruta.name,
                "estado": estado,
                "error": error
            })
            print(proceso, id_doc, estado, flush=True)

manifiesto = carpeta / "manifiesto.csv"
with manifiesto.open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(resultados[0]))
    w.writeheader()
    w.writerows(resultados)

zip_path = Path("datos/M2_documentos_prioritarios.zip")
with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as z:
    z.write(manifiesto, manifiesto.name)
    for item in resultados:
        ruta = carpeta / item["archivo"]
        if item["estado"] == "Descargado" and es_pdf(ruta):
            z.write(ruta, ruta.name)

print("PDF recuperados:", sum(x["estado"] == "Descargado" for x in resultados), "de", len(resultados))
print("ZIP:", zip_path.resolve())

import pandas as pd

errores = pd.read_csv(
    "datos/M2_documentos_prioritarios/manifiesto.csv"
)

print(errores["error"].value_counts().to_string())
