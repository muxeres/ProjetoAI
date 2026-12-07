import subprocess
import sys
import time

import httpx2

API_URL = "http://127.0.0.1:8000"
INTERFAZ_URL = "http://127.0.0.1:8081"


def esperar_salud(url: str, intentos: int = 20) -> bool:
    for _ in range(intentos):
        try:
            r = httpx2.get(url, timeout=2)
            if r.status_code == 200:
                return True
        except httpx2.HTTPError:
            pass
        time.sleep(1)
    return False


def ejecutar() -> bool:
    resultados = []
    try:
        up = subprocess.run(["docker", "compose", "up", "-d", "--build"], capture_output=True, text=True)
        resultados.append(("STK-1", "docker compose up levanta el stack", up.returncode == 0, up.stderr.strip() or "ok"))

        api_ok = esperar_salud(f"{API_URL}/bienvenido")
        resultados.append(("STK-2", "API responde en puerto 8000", api_ok, f"{API_URL}/bienvenido"))

        ui_ok = esperar_salud(f"{INTERFAZ_URL}/salud")
        resultados.append(("STK-3", "Interfaz responde en puerto 8081", ui_ok, f"{INTERFAZ_URL}/salud"))

        r_doc = httpx2.get(f"{API_URL}/docs", timeout=5)
        resultados.append(("STK-4", "Documentacion /docs accesible", r_doc.status_code == 200, f"HTTP {r_doc.status_code}"))

        r_val = httpx2.post(f"{API_URL}/consultas", json={"pregunta": "¿Cuál es el plazo para devolver?"}, timeout=5)
        resultados.append(("STK-5", "Consulta valida responde 200", r_val.status_code == 200 and "30 días" in r_val.text, f"HTTP {r_val.status_code}"))

        r_inv = httpx2.post(f"{API_URL}/consultas", json={"pregunta": ""}, timeout=5)
        resultados.append(("STK-6", "Entrada invalida responde 422", r_inv.status_code == 422, f"HTTP {r_inv.status_code}"))

        r_ui = httpx2.get(f"{INTERFAZ_URL}/preguntar", params={"texto": "devolucion"}, timeout=5)
        resultados.append(("STK-7", "Interfaz consulta API interna", r_ui.status_code == 200 and "30 días" in r_ui.text, f"HTTP {r_ui.status_code}"))
    finally:
        subprocess.run(["docker", "compose", "down"], capture_output=True, text=True)

    cumplidas = 0
    for id_, desc, ok, ev in resultados:
        print(f"{'PASA ' if ok else 'FALLA'} {id_} {desc} -> {ev}")
        cumplidas += 1 if ok else 0
    print(f"\n{cumplidas} de {len(resultados)} comprobaciones cumplidas")
    return cumplidas == len(resultados)


if __name__ == "__main__":
    sys.exit(0 if ejecutar() else 1)
