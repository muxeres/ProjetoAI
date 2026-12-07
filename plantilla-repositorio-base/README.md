# Asistente de Soporte — API y Web Multi-Contenedor

Servicio de consultas sobre manual de soporte implementado con **FastAPI** (`api`) e interfaz web (`interfaz`) orquestados mediante **Docker Compose**.

---

## 1. Requisitos

* **Docker Desktop** (con soporte para `docker compose` v2) abierto y en ejecución.
* **Git** para clonar el repositorio.
* *(Opcional, solo para ejecución o pruebas locales sin contenedores)* **Python 3.11+** con entorno virtual (`venv`).
* Puertos libres en el equipo anfitrión:
  * **`8000`**: API REST (`api`).
  * **`8081`**: Interfaz web (`interfaz`).

---

## 2. Configuración

1. Clona el repositorio y ubícate en la carpeta del proyecto:
   ```bash
   git clone [https://github.com/muxeres/ProjetoAI.git](https://github.com/muxeres/ProjetoAI.git)
   cd plantilla-repositorio-base
   ```

2. Crea tu archivo `.env` dentro de la carpeta `api/` a partir de `.env.example` (nunca subas `.env` al repositorio):
   ```bash
   cp .env.example api/.env
   ```

3. Completa las variables de entorno en `api/.env`:

| Variable | Descripción | Valor por defecto |
| :--- | :--- | :--- |
| `GEMINI_API_KEY` | Clave de API para el modelo generativo (opcional en modo simulado) | *(vacío)* |
| `ENTORNO` | Entorno de ejecución del servicio | `desarrollo` |

---

## 3. Cómo arrancar

Desde la carpeta `api/` (donde se encuentra `compose.yml`), construye las imágenes y levanta ambos servicios en segundo plano:

```bash
cd api
docker compose up -d --build
```

Docker Compose ejecutará automáticamente:
1. La construcción de las imágenes `api-clase:0.3` e `interfaz-clase:0.1`.
2. El arranque del contenedor `api` y la espera de su verificación de salud (`GET /bienvenido` en el puerto interno `8000`).
3. El arranque del contenedor `interfaz` una vez que `api` esté en estado `healthy`, exponiéndolo en `http://127.0.0.1:8081`.

---

## 4. Cómo comprobar que funciona

1. **Verificar el estado de los contenedores:**
   ```bash
   docker compose ps
   ```
   Ambos servicios (`api` e `interfaz`) deben aparecer con estado `Up (healthy)`.

2. **Probar la interfaz web en el navegador (puerto `8081`):**
   * Abre **`http://127.0.0.1:8081`**.
   * Escribe una consulta (por ejemplo, `¿Cuál es el plazo de devolucion?` o `¿Cuánto tarda el envio?`) y pulsa **Preguntar**.

3. **Probar los endpoints de la API directamente (puerto `8000`):**
   * Documentación interactiva Swagger UI: **`http://127.0.0.1:8000/docs`**
   * Comprobación de salud de la API:
     ```bash
     curl [http://127.0.0.1:8000/bienvenido](http://127.0.0.1:8000/bienvenido)
     ```
   * Consulta al endpoint principal (`POST /consultas_v2`):
     ```bash
     curl -X POST [http://127.0.0.1:8000/consultas_v2](http://127.0.0.1:8000/consultas_v2) \
       -H "Content-Type: application/json" \
       -d "{\"pregunta\": \"¿Cuál es el plazo para devolver un producto?\"}"
     ```
   * Salud de la interfaz y enlace interno con `api`:
     ```bash
     curl [http://127.0.0.1:8081/salud](http://127.0.0.1:8081/salud)
     ```

---

## 5. Cómo detener

Desde la carpeta `api/`:

* **Detener los contenedores conservando la red y volúmenes:**
  ```bash
  docker compose stop
  ```
  *(Para volver a iniciarlos sin reconstruir: `docker compose start`)*

* **Detener y eliminar contenedores y red privada:**
  ```bash
  docker compose down
  ```

---

## 6. Problemas frecuentes

* **Error `Cannot connect to the Docker daemon`:**
  Docker Desktop no está abierto. Inícialo, espera a que el icono indique *Engine running* y vuelve a ejecutar `docker compose up -d --build`.
* **Error `Bind for 0.0.0.0:8000 failed: port is already allocated`:**
  Tienes un servidor local (`uvicorn`) u otro contenedor usando el puerto `8000` o `8081`. Detén el proceso previo (`Ctrl+C` en la terminal donde corre `uvicorn` o `docker stop <contenedor>`) y reintenta.
* **`interfaz` devuelve `502 Bad Gateway` (`api_no_disponible`):**
  El contenedor `api` aún está arrancando o se detuvo. Revisa los registros con `docker compose logs api` y confirma que `API_URL` en `api/compose.yml` apunte a `http://api:8000`.
* **Los cambios en `index.html` o en los `.py` no se reflejan:**
  Reconstruye las imágenes con `--build`:
  ```bash
  docker compose up -d --build
  ```