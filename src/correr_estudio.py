"""Entrada única para ejecutar desde la raíz del proyecto."""
from pathlib import Path
import subprocess
import sys
from postproceso import main as postprocesar

ROOT = Path(__file__).resolve().parents[1]


def ejecutar(script, *args):
    return subprocess.run([sys.executable,str(ROOT/'src'/script),*args],cwd=ROOT).returncode


if __name__ == '__main__':
    apdl = ejecutar('ejecutar_apdl_base.py')
    estado = ejecutar('estudio.py','--fase','convergencia')
    malla = postprocesar()
    if estado or not malla:
        sys.exit('Sin malla justificada. Revisar salidas/verificacion.csv y los registros del último intento.')
    barrido = ejecutar('estudio.py','--fase','parametrico','--malla',malla)
    postprocesar()
    if apdl or barrido:
        sys.exit('Existen ejecuciones fallidas. Consultar registros antes de interpretar.')
