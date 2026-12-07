"""
Comprueba que todos los enlaces a Microsoft Learn del repositorio llevan el
identificador de Microsoft Learn Student Ambassador (wt.mc_id=studentamb_637257).

    python scripts/comprobar_enlaces_learn.py

Recorre los archivos de texto del repositorio, cuenta los enlaces a
learn.microsoft.com y lista los que no llevan el identificador. Termina con
código 1 si falta en alguno, para poder usarlo antes de subir cambios.

Cómo se añade a un enlace:
  - sin parámetros:   https://learn.microsoft.com/fabric/iq/overview?wt.mc_id=studentamb_637257
  - con parámetros:   …/kql-quick-reference?view=microsoft-fabric&wt.mc_id=studentamb_637257
  - con ancla:        …/troubleshooting?wt.mc_id=studentamb_637257#database-issues
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

IDENTIFICADOR = "wt.mc_id=studentamb_637257"
EXTENSIONES = {".md", ".ipynb", ".kql", ".py", ".yml", ".yaml", ".ttl", ".txt", ".example", ".ts", ".tsx", ".json"}
CARPETAS_FUERA = {".git", "node_modules", "dist", "__pycache__", ".venv"}
ENLACE = re.compile(r"https://learn\.microsoft\.com[^\s)>\"'\]\\]*")


def main() -> int:
    raiz = Path(__file__).resolve().parent.parent
    total, sin_id = 0, []
    for archivo in sorted(raiz.rglob("*")):
        if not archivo.is_file() or archivo.suffix not in EXTENSIONES:
            continue
        if CARPETAS_FUERA & set(archivo.relative_to(raiz).parts):
            continue
        if archivo.name == "package-lock.json" or archivo == Path(__file__).resolve():
            continue
        try:
            texto = archivo.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for numero, linea in enumerate(texto.splitlines(), start=1):
            for enlace in ENLACE.findall(linea):
                total += 1
                if IDENTIFICADOR not in enlace:
                    sin_id.append(f"{archivo.relative_to(raiz)}:{numero}: {enlace}")
    print(f"Enlaces a Microsoft Learn: {total}")
    if sin_id:
        print(f"Sin el identificador ({len(sin_id)}):")
        print("\n".join("  " + s for s in sin_id))
        return 1
    print(f"Todos llevan {IDENTIFICADOR}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
