
import json
import os

# Obtener la carpeta raíz del proyecto (donde está app.py)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # carpeta Controllers
ROOT_DIR = os.path.dirname(BASE_DIR)                  # sube un nivel a la raíz
JSON_PATH = os.path.join(ROOT_DIR, "meteorites_data.json")

with open(JSON_PATH, "r", encoding="utf-8") as f:
    datos = json.load(f)


def Listameteoros():
    """Return all NEO names from the local catalog."""
    return [neo["name"] for neo in datos["neos"]]


def _find_neo(name):
    """Find a NEO entry by exact name, or return None."""
    if not name:
        return None
    for neo in datos["neos"]:
        if name == neo["name"]:
            return neo
    return None


def infoasteroide(name):
    return _find_neo(name)


def velocidad(name):
    return _find_neo(name)


def todos(name):
    return _find_neo(name)


def top_impacto(n=5):
    """Return the top n NEOs ordered by impact energy in megatons."""
    lista = sorted(
        datos["neos"],
        key=lambda neo: neo.get("impact_stats", {}).get("energy_megatons", 0),
        reverse=True,
    )
    return lista[:n]





    
