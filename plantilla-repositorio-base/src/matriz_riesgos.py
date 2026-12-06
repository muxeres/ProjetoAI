import json
from pathlib import Path


def puntaje_riesgo(probabilidad: int, impacto: int) -> int:
    return probabilidad * impacto


def categoria_riesgo(puntaje: int) -> str:
    if puntaje >= 15:
        return "CRITICO"
    if puntaje >= 9:
        return "ALTO"
    if puntaje >= 4:
        return "MEDIO"
    return "BAJO"


def esta_en_el_limite(probabilidad: int, impacto: int) -> bool:
    categoria_actual = categoria_riesgo(puntaje_riesgo(probabilidad, impacto))
    vecinos = [
        (probabilidad + 1, impacto),
        (probabilidad - 1, impacto),
        (probabilidad, impacto + 1),
        (probabilidad, impacto - 1),
    ]
    for p2, i2 in vecinos:
        if not (1 <= p2 <= 5 and 1 <= i2 <= 5):
            continue
        if categoria_riesgo(puntaje_riesgo(p2, i2)) != categoria_actual:
            return True
    return False


def cargar_matriz_json(ruta: str | Path = "docs/matriz_riesgos.json") -> list[dict]:
    archivo = Path(ruta)
    raw = json.loads(archivo.read_text(encoding="utf-8"))
    items = raw.get("riesgos", raw) if isinstance(raw, dict) else raw
    filas = []
    for item in items:
        prob = int(item.get("probabilidad", 1))
        imp = int(item.get("impacto", 1))
        pts = int(item.get("puntaje", puntaje_riesgo(prob, imp)))
        cat = str(item.get("categoria", categoria_riesgo(pts)))
        desc = str(item.get("riesgo") or item.get("descripcion") or item.get("titulo", ""))
        al_limite = bool(item.get("al_limite", esta_en_el_limite(prob, imp)))
        filas.append(
            {
                "riesgo": desc,
                "probabilidad": prob,
                "impacto": imp,
                "puntaje": pts,
                "categoria": cat,
                "al_limite": al_limite,
            }
        )
    return filas


if __name__ == "__main__":
    filas = cargar_matriz_json("docs/matriz_riesgos.json")
    print("=" * 48)
    print("PASO 3: mi matriz de riesgos (ordenada por puntaje)")
    print("=" * 48)
    for r in sorted(filas, key=lambda x: -x["puntaje"]):
        marca = " [AL LIMITE]" if r["al_limite"] else ""
        print(f"{r['categoria']:8} ({r['puntaje']:2}) - {r['riesgo']}{marca}")