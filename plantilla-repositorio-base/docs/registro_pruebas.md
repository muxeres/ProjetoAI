# Registro de pruebas de la API
Fecha: 2026-12-06
Servicio probado: http://127.0.0.1:8000 (cliente: httpx2)
Resultado: 14 de 14 casos cumplidos

| Caso | Descripción | Petición | Esperado | Obtenido | Resultado |
|---|---|---|---|---|---|
| V-01 | CA-01: consulta con respuesta en el manual | POST /consultas_v2 {"pregunta": "Cual es el plazo para devo... | 200 | 200 | PASA |
| V-02 | CA-03: consulta sin cobertura en el manual | POST /consultas_v2 {"pregunta": "Venden gift cards?"} | 200 | 200 | PASA |
| V-03 | CA-04: estado de un pedido existente | GET /envios/PED-1001 | 200 | 200 | PASA |
| V-04 | CA-05: comprobacion de bienvenida | GET /bienvenido | 200 | 200 | PASA |
| I-01 | falta el campo pregunta | POST /consultas_v2 {} | 422 | 422 | PASA |
| I-02 | pregunta vacia | POST /consultas_v2 {"pregunta": ""} | 422 | 422 | PASA |
| I-03 | pregunta solo con espacios | POST /consultas_v2 {"pregunta": "   "} | 422 | 422 | PASA |
| I-04 | pregunta de 600 caracteres | POST /consultas_v2 {"pregunta": "aaaaaaaaaaaaaaaaaaaaaaaaaa... | 422 | 422 | PASA |
| I-05 | pregunta con tipo incorrecto | POST /consultas_v2 {"pregunta": 123} | 422 | 422 | PASA |
| I-06 | cuerpo que no es JSON valido | POST /consultas_v2 {"pregunta": | 422 | 422 | PASA |
| I-07 | identificador de pedido mal formado | GET /envios/ABC | 422 | 422 | PASA |
| I-08 | pedido que no existe | GET /envios/PED-9999 | 404 | 404 | PASA |
| I-09 | metodo no permitido | GET /consultas_v2 | 405 | 405 | PASA |
| I-10 | ruta que no existe | GET /ruta-inexistente | 404 | 404 | PASA |
