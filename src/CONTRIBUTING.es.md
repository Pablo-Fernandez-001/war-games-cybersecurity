# Contribuir

**English:** [English version](CONTRIBUTING.md)

Las contribuciones deben ser originales, reproducibles y seguras para un laboratorio local. El catálogo no copia máquinas, flags, textos ni soluciones de HTB, Black Hat, DEF CON u otras plataformas; toma como referencia únicamente formatos públicos de aprendizaje progresivo, ejercicios prácticos y rutas por rol.

## Para proponer un laboratorio

1. Añade un directorio numerado dentro de `../red/`, `../blue/` o `../purple/`; por ejemplo `../red/25-nuevo-tema/`.
2. Incluye `GUIA.md`, `lab.json` y `surrender/SOLUCION.es.md`. Describe nivel, objetivo, alcance, perfil Compose (si aplica), pasos, evidencia, limpieza y criterio de éxito.
3. Incluye tareas Red, Blue y Purple o explica qué equipos participan y qué artefacto comparten.
4. Incluye solución razonada en `surrender/`, datos 100% sintéticos y mitigación/retest.
5. Si el laboratorio añade un servicio, limita puertos a `127.0.0.1`, redes a `internal: true`, privilegios, capacidades, procesos, memoria y CPU. No montes el host ni el socket de Docker.

## No aceptar

- Malware funcional, ransomware, spyware, robo de credenciales, exfiltración, persistencia, evasión o movimiento lateral automatizado.
- Instrucciones que alcancen redes, cuentas, radios, dispositivos o servicios externos.
- Datos personales, secretos, muestras reales sin licencia/procedencia clara o contenido copiado de terceros.
- Contenedores privilegiados, host networking, puertos públicos, Docker socket o descargas/ejecuciones de payloads externos.

## Comprobaciones locales

Desde la raíz del proyecto, ejecuta `python src\scripts\generate_labs.py`, `docker compose config`, las pruebas de `web-demo`, `api-lab\tests`, `blue\23-correlacion\tests` y `src\laboratorio\dmz-range\tests`. Verifica que los perfiles inicien un solo laboratorio, que el gateway solo publique loopback, que las APIs privadas no tengan puertos y que todos los enlaces relativos y carpetas `surrender/` existan. Los parsers Blue 20 y 23 empiezan incompletos; sus pruebas deben pasar tras implementar cada reto. No añadas dependencias sin necesidad.

Antes de publicar en comunidad, el proyecto necesita escoger y añadir una licencia compatible con todos los aportes y dependencias; este repositorio aún no declara una licencia.
