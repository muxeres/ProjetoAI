# Asistente de Soporte — API y Web Multi-Contenedor

Servicio de consultas sobre manual de soporte implementado con **FastAPI** (`api`) e interfaz web (`interfaz`) orquestados mediante **Docker Compose**.

## Requisitos

* **Docker Desktop** (con soporte para `docker compose` v2) abierto y en ejecución.
* **Git** para clonar el repositorio.
* **Python 3.11+** con entorno virtual (`venv`) para ejecutar los scripts de verificación (`verificar_dockerfile.py`, `buscar_secretos.py`, `verificar_stack.py`, `verificar_entrega.py`).
* Puertos libres en el equipo anfitrión: `8000` (API) y `8081` (interfaz web).

## Configuración

1. Clona el repositorio y ubícate en la carpeta raíz del proyecto:
   ```bash
   git clone [https://github.com/muxeres/ProjetoAI.git](https://github.com/muxeres/ProjetoAI.git)
   cd plantilla-repositorio-base
   ```

2. Crea tu archivo `.env` a partir de `.env.example` (nunca subas `.env` al repositorio):
   ```bash
   cp .env.example .env
   ```

3. Configura las variables de entorno en `.env`:

| Variable | Descripción | Valor por defecto |
| :--- | :--- | :--- |
| `GEMINI_API_KEY` | Clave de API para el modelo generativo (opcional en modo simulado) | *(vacío)* |
| `ENTORNO` | Entorno de ejecución del servicio | `desarrollo` |

## Cómo arrancar

Desde la raíz del repositorio (donde se encuentra `compose.yaml`), construye las imágenes y levanta ambos servicios:

```bash
docker compose up -d --build
```

Docker Compose construirá `api-clase:0.3` e `interfaz-clase:0.1`, esperará a que `api` pase su comprobación de salud en `http://127.0.0.1:8000/bienvenido` y levantará la interfaz web en **`http://127.0.0.1:8081`**.

## Cómo comprobar que funciona

1. **Estado de los contenedores:**
   ```bash
   docker compose ps
   ```
   Ambos servicios (`api` e `interfaz`) deben mostrar `Up (healthy)`.

2. **Interfaz web (puerto `8081`):**
   * Abre **`http://127.0.0.1:8081`** en el navegador.
   * Escribe una consulta (por ejemplo, `¿Cuál es el plazo de devolucion?` o `¿Cuánto tarda el envio?`) y pulsa **Preguntar**.

3. **API REST (puerto `8000`):**
   * Documentación interactiva: **`http://127.0.0.1:8000/docs`**
   * Salud de la API: `curl http://127.0.0.1:8000/bienvenido`
   * Salud de la interfaz: `curl http://127.0.0.1:8081/salud`
   * Consulta directa (`POST /consultas_v2`):
     ```bash
     curl -X POST [http://127.0.0.1:8000/consultas_v2](http://127.0.0.1:8000/consultas_v2) \
       -H "Content-Type: application/json" \
       -d "{\"pregunta\": \"¿Cuál es el plazo para devolver?\"}"
     ```

## Cómo detener

Desde la raíz del repositorio:

* **Detener contenedores conservando red y volúmenes:**
  ```bash
  docker compose stop
  ```
* **Detener y eliminar contenedores y red privada:**
  ```bash
  docker compose down
  ```

## Problemas frecuentes

* **Error `Cannot connect to the Docker daemon`:** Docker Desktop no está abierto. Inícialo y vuelve a ejecutar `docker compose up -d --build`.
* **Error `port is already allocated` en `8000` o `8081`:** Detén cualquier instancia local de `uvicorn` u otro contenedor que ocupe esos puertos antes de levantar el stack.
* **`interfaz` devuelve `502 Bad Gateway`:** Revisa los logs con `docker compose logs api` para confirmar que el backend arrancó correctamente.
* **Cambios en `api/interfaz/index.html` o en código Python no reflejados:** Reconstruye con `docker compose up -d --build`.