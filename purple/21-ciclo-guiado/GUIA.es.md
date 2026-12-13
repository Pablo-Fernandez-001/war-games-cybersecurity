# 21 — Ciclo guiado Red→Blue→Purple

**English:** [English version](GUIA.md)

**Equipo:** Purple Team de validación.<br>
**Dificultad del reto:** D1 — Guiado: operación conocida con pasos explícitos.<br>
**Profundidad profesional demostrada:** T3 — Integrado: evidencia entre sistemas/roles, handoff, remediación y retest independiente.<br>
**Ruta de certificación orientativa:** MITRE ATT&CK Defender Purple Teaming Methodology y validación cruzada Red/Blue; Purple 00–29 aporta práctica metodológica, no equivalencia. Consulta `src\CERTIFICACIONES.es.md`; no es equivalencia oficial.<br>

**Tiempo estimado:** 60 min (estimación, aún no medida con cohortes).<br>
**Prerrequisitos:** Conocer Red/Blue 20 y seguir el runbook de Purple 21.<br>
**Objetivo:** Completar con runbook el ciclo de una prueba conocida, su señal defensiva, corrección y retest.

## Preparación

Lee `../../src/REGLAS.es.md`. El perfil Compose exclusivo es `purple-21`. Desde la raíz ejecuta `src\scripts\iniciar-laboratorio.ps1 -Equipo purple -Numero 21`. El lanzador detiene otros servicios de este proyecto antes de iniciar este reto. API de práctica: `http://127.0.0.1:8082`. API de referencia corregida: `http://127.0.0.1:8083`. Detén el reto con `src\scripts\detener-laboratorio.ps1`. Artefacto: `../../src/laboratorio/api-lab/README.es.md`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Inicia el perfil purple-21 y desde la raíz ejecuta `python src\laboratorio\api-lab\compare_matrix.py`; relaciona cada resultado con el evento sintético y completa la ficha de handoff usando el orden indicado.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
