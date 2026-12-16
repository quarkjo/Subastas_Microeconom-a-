from pathlib import Path
import subprocess
import sys
import os

raiz = Path(__file__).resolve().parent

scripts = [
    "19_analisis_descriptivo_M2.py",
    "20_contraste_estadistico_M2.py",
    "21_simulacion_subastas_M2.py",
    "22_graficas_M2.py",
]

datos = [
    "M2_base_analisis_v12.csv",
    "M2_bitacora_integrada_v12.csv",
    "M2_secop_limpio.csv",
]

for archivo in datos:
    ruta = raiz / "datos" / archivo
    if not ruta.is_file():
        raise FileNotFoundError(ruta)

entorno = os.environ.copy()
entorno["MPLBACKEND"] = "Agg"

print("PROYECTO M2 - MICROECONOMIA II", flush=True)
print("Directorio:", raiz, flush=True)

for script in scripts:
    print("\nEjecutando:", script, flush=True)

    subprocess.run(
        [
            sys.executable,
            "-u",
            str(raiz / "semana14_mecanismos" / script)
        ],
        cwd=raiz,
        env=entorno,
        check=True
    )

    print("Completado:", script, flush=True)

print("\nREPRODUCCION FINALIZADA CORRECTAMENTE")
