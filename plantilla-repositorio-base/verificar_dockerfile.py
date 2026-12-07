import sys
from pathlib import Path

REGLAS = [
    ("DF-1", "Imagen base con etiqueta fija (sin :latest)", lambda t: "FROM " in t and ":latest" not in t),
    ("DF-2", "Define WORKDIR", lambda t: "WORKDIR " in t),
    ("DF-3", "Copia requirements.txt antes del codigo", lambda t: "COPY requirements.txt" in t),
    ("DF-4", "Instala dependencias sin cache (--no-cache-dir)", lambda t: "--no-cache-dir" in t),
    ("DF-5", "Ejecuta con usuario sin privilegios (USER)", lambda t: "\nUSER " in t and "USER root" not in t),
    ("DF-6", "Declara HEALTHCHECK", lambda t: "HEALTHCHECK " in t),
    ("DF-7", "Declara CMD o ENTRYPOINT", lambda t: "CMD " in t or "ENTRYPOINT " in t),
]


def verificar(ruta: str) -> bool:
    archivo = Path(ruta)
    if not archivo.exists():
        print(f"ERROR: no existe {ruta}")
        return False
    texto = archivo.read_text(encoding="utf-8")
    cumplidas = 0
    for id_, desc, fn in REGLAS:
        ok = fn(texto)
        print(f"{'PASA ' if ok else 'FALLA'} {id_} {desc}")
        cumplidas += 1 if ok else 0
    print(f"\n{cumplidas} de {len(REGLAS)} reglas cumplidas")
    return cumplidas == len(REGLAS)


if __name__ == "__main__":
    objetivo = sys.argv[1] if len(sys.argv) > 1 else "Dockerfile"
    sys.exit(0 if verificar(objetivo) else 1)
