# 20 — Ciclo API: prueba, evento y corrección

**English:** [English version](GUIA.md)

**Equipo:** Purple Team de validación.<br>
**Dificultad del reto:** D3 — Práctico: varios pasos independientes y resolución de problemas.<br>
**Profundidad profesional demostrada:** T2 — Operativo local: tarea ejecutable con resultado y verificación reproducibles.<br>
**Ruta de certificación orientativa:** MITRE ATT&CK Defender Purple Teaming Methodology y validación cruzada Red/Blue; Purple 00–29 aporta práctica metodológica, no equivalencia. Consulta `src\CERTIFICACIONES.es.md`; no es equivalencia oficial.<br>

**Tiempo estimado:** 120 min (estimación, aún no medida con cohortes).<br>
**Prerrequisitos:** HTTP, lectura de JSON logs, pruebas automatizadas y los laboratorios Red/Blue 20.<br>
**Objetivo:** Demostrar el ciclo Red→Blue→Purple en una API local de datos ficticios.

## Preparación

Lee `../../src/REGLAS.es.md`. El perfil Compose exclusivo es `purple-20`. Desde la raíz ejecuta `src\scripts\iniciar-laboratorio.ps1 -Equipo purple -Numero 20`. El lanzador detiene otros servicios de este proyecto antes de iniciar este reto. API de práctica: `http://127.0.0.1:8082`. API de referencia corregida: `http://127.0.0.1:8083`. Detén el reto con `src\scripts\detener-laboratorio.ps1`. Artefacto: `../../src/laboratorio/api-lab/README.es.md`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Ejecuta `python src\laboratorio\api-lab\compare_matrix.py`; correlaciona los resultados con `docker compose logs api-practice api-reference`, identifica el control faltante y valida que la referencia mantenga acceso propietario y deniegue el acceso cruzado.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
