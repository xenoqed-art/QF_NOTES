#!/usr/bin/env python3
from datetime import date, timedelta
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

RETOS_DIR = Path(__file__).resolve().parent
BASE_DIR = RETOS_DIR.parent
SCRIPTS_DIR = BASE_DIR / "scripts"
PLANTILLAS_DIR = RETOS_DIR / "plantillas"
PRUEBAS_DIR = RETOS_DIR / "pruebas"
TMP_DIR = RETOS_DIR / ".tmp"
PROGRESO_FILE = RETOS_DIR / "progreso.json"


def cargar_progreso() -> dict:
    if PROGRESO_FILE.exists():
        return json.loads(PROGRESO_FILE.read_text(encoding="utf-8"))
    return {"xp": 0, "racha": 0, "ultimo_dia": None, "retos": {}}


def guardar_progreso(data: dict) -> None:
    PROGRESO_FILE.write_text(
        json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8"
    )


def buscar_plantillas() -> list[Path]:
    return sorted(PLANTILLAS_DIR.rglob("*.py"))


def buscar_script_maestro(nombre_reto: str) -> Path | None:
    return next(SCRIPTS_DIR.rglob(f"{nombre_reto}.py"), None)


def buscar_prueba(nombre_reto: str) -> Path | None:
    return next(PRUEBAS_DIR.rglob(f"{nombre_reto}_test.py"), None)


def lineas_de_codigo(ruta: Path) -> list[str]:
    lineas = []
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        limpia = linea.strip()
        if limpia and not limpia.startswith("#"):
            lineas.append(limpia)
    return lineas


def tiene_codigo_nuevo(plantilla: Path, practica: Path) -> bool:
    codigo_practica = lineas_de_codigo(practica)
    return bool(codigo_practica) and codigo_practica != lineas_de_codigo(plantilla)


def actualizar_racha(progreso: dict, hoy: str) -> None:
    ayer = (date.today() - timedelta(days=1)).isoformat()
    ultimo = progreso.get("ultimo_dia")
    if ultimo == hoy:
        return
    progreso["racha"] = progreso.get("racha", 0) + 1 if ultimo == ayer else 1
    progreso["ultimo_dia"] = hoy


def jugar_reto(plantilla: Path, progreso: dict) -> None:
    nombre = plantilla.stem
    prueba = buscar_prueba(nombre)
    if not prueba:
        print(f"\n[!] Falta la prueba automatica: retos/pruebas/{nombre}_test.py")
        return

    TMP_DIR.mkdir(parents=True, exist_ok=True)
    practica = TMP_DIR / f"practica_{nombre}.py"
    if not practica.exists():
        shutil.copy2(plantilla, practica)

    editor = os.environ.get("EDITOR", "nvim")
    errores = 0
    uso_pista = False

    while True:
        print(f"\n=== Reto: {nombre} ===")
        print("[1] Editar en Neovim   [2] Validar solucion   [3] Ver pista   [4] Reiniciar borrador   [0] Volver")
        accion = input("> ").strip()

        if accion == "1":
            subprocess.run([editor, str(practica)], check=False)

        elif accion == "2":
            if not tiene_codigo_nuevo(plantilla, practica):
                print("\n[!] Todavia no escribiste codigo nuevo en tu archivo de practica.")
                continue

            env = os.environ.copy()
            env["PRACTICA_PATH"] = str(practica)
            env["MPLBACKEND"] = "Agg"

            resultado = subprocess.run(
                [sys.executable, str(prueba)],
                env=env,
                capture_output=True,
                text=True,
            )

            if resultado.returncode == 0:
                hoy = date.today().isoformat()
                xp_ganada = 5 if uso_pista else (15 if errores == 0 else 10)
                progreso["xp"] = progreso.get("xp", 0) + xp_ganada
                actualizar_racha(progreso, hoy)

                stats = progreso.setdefault("retos", {}).setdefault(
                    nombre, {"completado": 0, "dias_sin_pista": []}
                )
                stats["completado"] += 1
                if not uso_pista and hoy not in stats["dias_sin_pista"]:
                    stats["dias_sin_pista"].append(hoy)

                guardar_progreso(progreso)
                practica.unlink(missing_ok=True)  # Auto-reset al aprobar

                nivel = progreso["xp"] // 100 + 1
                print(f"\n[OK] Reto superado (+{xp_ganada} XP) | Nivel {nivel} | Racha: {progreso['racha']} dia(s)")
                print("El borrador temporal se elimino automaticamente para tu proximo intento.")
                break
            else:
                errores += 1
                print("\n[X] La validacion fallo. Tu progreso en .tmp se conserva:")
                if resultado.stdout.strip():
                    print(resultado.stdout.strip())
                if resultado.stderr.strip():
                    print(resultado.stderr.strip())

        elif accion == "3":
            maestro = buscar_script_maestro(nombre)
            if maestro and maestro.exists():
                uso_pista = True
                print(f"\n--- Pista ({maestro.relative_to(BASE_DIR)}) ---")
                print(maestro.read_text(encoding="utf-8"))
                print("--- Fin de pista (XP maxima de este intento: +5) ---")
            else:
                print(f"\n[!] No se encontro '{nombre}.py' dentro de scripts/.")

        elif accion == "4":
            shutil.copy2(plantilla, practica)
            print("\n[*] Borrador reiniciado desde la plantilla limpia.")

        elif accion == "0":
            break


def main() -> None:
    while True:
        progreso = cargar_progreso()
        plantillas = buscar_plantillas()
        nivel = progreso.get("xp", 0) // 100 + 1

        print("\n==========================================")
        print(f" QF_NOTES RETOS | Nivel {nivel} | {progreso.get('xp', 0)} XP | Racha: {progreso.get('racha', 0)}d")
        print("==========================================")

        if not plantillas:
            print("Aun no hay plantillas en retos/plantillas/.")
            return

        for i, p in enumerate(plantillas, 1):
            stats = progreso.get("retos", {}).get(p.stem, {})
            dias = len(stats.get("dias_sin_pista", []))
            marca = "[x3]" if dias >= 3 else f"[{dias}/3]"
            en_curso = " (en curso)" if (TMP_DIR / f"practica_{p.stem}.py").exists() else ""
            print(f"  {i}. {p.stem} {marca}{en_curso}")

        print("  0. Salir")
        eleccion = input("\nElige un reto: ").strip()
        if eleccion == "0":
            break
        if eleccion.isdigit() and 1 <= int(eleccion) <= len(plantillas):
            jugar_reto(plantillas[int(eleccion) - 1], progreso)


if __name__ == "__main__":
    main()
