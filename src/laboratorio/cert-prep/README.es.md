# Paquete sintético para prácticas avanzadas

**English:** [English version](README.md)

Este caso se comparte entre Red 22–24, Blue 22–24 y Purple 22–24. Solo contiene identidades, respuestas, trazas y registros inventados; no representa tráfico ni una organización real.

- `evidence/scope.json`: alcance local, política de acceso esperada y versión del escenario.
- `evidence/web-events.jsonl`, `evidence/api-events.jsonl`: observaciones de práctica/referencia con ruido y correlaciones incompletas.
- `evidence/flows.csv`: resumen sintético que debe tratarse como corroboración limitada, no como prueba de identidad.
- `verify_controls.py`: matriz fija para `127.0.0.1:8080–8083`. Acepta únicamente `--practice` o `--full`; no recibe hosts configurables.

El caso de práctica muestra intencionalmente una autorización cruzada incorrecta y una configuración pública ficticia. La referencia endurecida conserva lecturas propias y rechaza el acceso cruzado/anónimo. Los ejercicios nunca requieren payloads, credenciales reales, evasión, persistencia ni acceso a redes externas.
