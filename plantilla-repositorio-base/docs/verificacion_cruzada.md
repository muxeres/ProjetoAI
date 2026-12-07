# Verificación cruzada del despliegue
Revisor: Carola Guerrero (autorrevisión diferida)
Repositorio revisado: plantilla-repositorio-base (rama main)
Fecha: 2026-12-06
Se siguió únicamente: README.md

## Resultado por criterio
- VC-1 (clon limpio): PASA - tras corregir el hallazgo 1, el repositorio levanta desde compose.yaml en la raíz sin archivos locales extra.
- VC-2 (configuración documentada): PASA - .env.example lista GEMINI_API_KEY y ENTORNO, y README.md documenta ambas variables.
- VC-3 (arranque con un comando): PASA - docker compose up -d --build construye y levanta api e interfaz sin errores.
- VC-4 (servicios sanos y alcanzables): PASA - api e interfaz alcanzan estado healthy y responden en los puertos 8000 y 8081.
- VC-5 (comportamiento verificable): PASA - python verificar_stack.py cumple 7 de 7 comprobaciones.
- VC-6 (sin secretos y apagado limpio): PASA - buscar_secretos.py cumple 5 de 5 y docker compose down limpia todos los contenedores.

## Hallazgos
- Hallazgo 1 (VC-1): compose.yml estaba únicamente dentro de api/, por lo que ejecutar docker compose desde la raíz fallaba al seguir el README.
  Decisión: aceptado - se incorporó compose.yaml en la raíz apuntando a los contextos ./api y ./api/interfaz y se verificó de nuevo.
- Hallazgo 2 (VC-4): api/interfaz/Dockerfile copiaba solo main.py sin incluir index.html para la vista web.
  Decisión: aceptado - se actualizó COPY main.py index.html ./ en api/interfaz/Dockerfile y se reconstruyó la imagen interfaz-clase:0.1.