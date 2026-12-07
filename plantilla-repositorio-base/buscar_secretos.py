import re
import subprocess
import sys
from pathlib import Path

PATRON_SECRETO = re.compile(r"(AIza[0-9A-Za-z\-_]{20,}|sk-[0-9A-Za-z]{20,}|ghp_[0-9A-Za-z]{20,})")
ARCHIVOS_REVISAR = ["compose.yaml", ".env.example", "Dockerfile", "interfaz/Dockerfile"]


def comprobar_gitignore():
    gi = Path(".gitignore")
    if not gi.exists():
        return False, "no existe .gitignore"
    lineas = [l.strip() for l in gi.read_text(encoding="utf-8").splitlines()]
    return (".env" in lineas), ".env esta en .gitignore" if ".env" in lineas else ".env falta en .gitignore"


def comprobar_env_example():
    ej = Path(".env.example")
    if not ej.exists():
        return False, "no existe .env.example"
    texto = ej.read_text(encoding="utf-8")
    for linea in texto.splitlines():
        if "KEY=" in linea and linea.split("=", 1)[1].strip():
            return False, "GEMINI_API_KEY tiene valor en .env.example"
    return True, ".env.example no contiene valores secretos"


def comprobar_git_tracked():
    r = subprocess.run(["git", "ls-files", ".env"], capture_output=True, text=True)
    tracked = r.stdout.strip()
    return tracked == "", ".env no esta rastreado por git" if not tracked else ".env esta rastreado en git"


def comprobar_archivos_texto():
    for ruta in ARCHIVOS_REVISAR:
        p = Path(ruta)
        if p.exists() and PATRON_SECRETO.search(p.read_text(encoding="utf-8")):
            return False, f"posible secreto encontrado en {ruta}"
    return True, "archivos de configuracion limpios"


def comprobar_imagen(imagen: str | None):
    if not imagen:
        return True, "sin imagen especificada (omitiendo inspeccion de imagen)"
    r = subprocess.run(["docker", "inspect", imagen], capture_output=True, text=True)
    if r.returncode != 0:
        return False, f"no se pudo inspeccionar la imagen {imagen}"
    if PATRON_SECRETO.search(r.stdout):
        return False, f"secreto detectado en metadatos de {imagen}"
    return True, f"imagen {imagen} sin secretos expuestos"


def ejecutar(imagen: str | None = None) -> bool:
    pruebas = [
        ("SEC-1", ".env excluido en .gitignore", comprobar_gitignore),
        ("SEC-2", ".env.example sin valores reales", comprobar_env_example),
        ("SEC-3", ".env fuera de git", comprobar_git_tracked),
        ("SEC-4", "archivos de composicion sin claves", comprobar_archivos_texto),
        ("SEC-5", "imagen sin secretos", lambda: comprobar_imagen(imagen)),
    ]
    cumplidas = 0
    for id_, desc, fn in pruebas:
        ok, ev = fn()
        print(f"{'PASA ' if ok else 'FALLA'} {id_} {desc} -> {ev}")
        cumplidas += 1 if ok else 0
    print(f"\n{cumplidas} de {len(pruebas)} comprobaciones cumplidas")
    return cumplidas == len(pruebas)


if __name__ == "__main__":
    img = sys.argv[1] if len(sys.argv) > 1 else None
    sys.exit(0 if ejecutar(img) else 1)
