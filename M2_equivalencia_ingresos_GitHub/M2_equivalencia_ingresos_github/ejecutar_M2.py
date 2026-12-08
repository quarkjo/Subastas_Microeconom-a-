"""Reproduce la exploración y la gráfica teórica sin conexión a Internet."""
from pathlib import Path
import subprocess
import sys

RAIZ = Path(__file__).resolve().parent
for nombre in ("05_verificar_M2.py", "06_diagnostico_M2.py", "07_simulacion_teorica.py", "08_resumen.py"):
    print(f"\n=== {nombre} ===", flush=True)
    subprocess.run([sys.executable, str(RAIZ / "scripts" / nombre)], cwd=RAIZ, check=True)
