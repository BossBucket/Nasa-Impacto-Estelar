# ruff: noqa: N999 - package directory name is "Simulacion" by project convention
import sys
from pathlib import Path

SIMULACION_DIR = Path(__file__).resolve().parents[1]
if str(SIMULACION_DIR) not in sys.path:
    sys.path.insert(0, str(SIMULACION_DIR))
