"""Vérification de l'environnement de la formation Big Data.

Exécutez ``python check_env.py`` après installation. Le script importe chaque
bibliothèque nécessaire et affiche sa version. Aucune erreur n'est levée : un
résumé final liste les éventuels paquets manquants.

Spark (pyspark) nécessite en plus une installation de Java 17+. Un test
optionnel vérifie que ``java`` est accessible.
"""

from __future__ import annotations

import importlib
import shutil
import subprocess
import sys
from dataclasses import dataclass


@dataclass
class Package:
    import_name: str
    pip_name: str
    min_version: str | None = None


REQUIRED: list[Package] = [
    Package("numpy", "numpy", "1.26"),
    Package("scipy", "scipy", "1.11"),
    Package("pandas", "pandas", "2.1"),
    Package("pyarrow", "pyarrow", "15.0"),
    Package("duckdb", "duckdb", "0.10"),
    Package("pyspark", "pyspark", "3.5"),
    Package("sklearn", "scikit-learn", "1.4"),
    Package("matplotlib", "matplotlib", "3.8"),
    Package("seaborn", "seaborn", "0.13"),
    Package("plotly", "plotly", "5.20"),
    Package("streamlit", "streamlit", "1.33"),
    Package("jupyterlab", "jupyterlab", "4.0"),
    Package("faker", "faker", "24.0"),
]

OPTIONAL: list[Package] = [
    Package("confluent_kafka", "confluent-kafka", "2.3"),
]


def _version(module) -> str:
    for attr in ("__version__", "VERSION", "version"):
        v = getattr(module, attr, None)
        if v is not None:
            return str(v)
    return "?"


def _check(packages: list[Package], missing: list[str]) -> None:
    for pkg in packages:
        try:
            mod = importlib.import_module(pkg.import_name)
        except ImportError:
            print(f"  [KO]  {pkg.pip_name:20s}  non installé")
            missing.append(pkg.pip_name)
            continue
        print(f"  [OK]  {pkg.pip_name:20s}  {_version(mod)}")


def _check_java() -> None:
    java = shutil.which("java")
    if java is None:
        print("  [KO]  java                  introuvable (requis par Spark)")
        print("        → installer un JDK 17+ : https://adoptium.net")
        return
    try:
        out = subprocess.run(
            ["java", "-version"], capture_output=True, text=True, check=False
        )
        line = (out.stderr or out.stdout).splitlines()[0] if (out.stderr or out.stdout) else "?"
        print(f"  [OK]  java                  {line}")
    except Exception:  # noqa: BLE001
        print(f"  [OK]  java                  présent ({java})")


def main() -> int:
    print(f"Python : {sys.version.split()[0]}")
    print("-" * 60)
    missing: list[str] = []

    print("Paquets requis :")
    _check(REQUIRED, missing)

    print("\nPaquets optionnels (TPs streaming Docker) :")
    _check(OPTIONAL, [])

    print("\nJava (requis par Spark) :")
    _check_java()

    print("-" * 60)
    if missing:
        print(f"{len(missing)} paquet(s) requis manquant(s). Installer avec :")
        print(f"    pip install {' '.join(missing)}")
        return 1
    print("Environnement prêt. Bon Big Data !")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
