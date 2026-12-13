# 01 — Prueba de aceptación web

**English:** [English version](GUIA.md)

**Equipo:** Purple Team de validación.<br>
**Dificultad del reto:** D2 — Aplicado: evidencia acotada y alternativas limitadas.<br>
**Profundidad profesional demostrada:** T1 — Muestra de trabajo: análisis acotado; la operación completa no se demuestra.<br>
**Ruta de certificación orientativa:** MITRE ATT&CK Defender Purple Teaming Methodology y validación cruzada Red/Blue; Purple 00–29 aporta práctica metodológica, no equivalencia. Consulta `src\CERTIFICACIONES.es.md`; no es equivalencia oficial.<br>

**Tiempo estimado:** 30 min (estimación, aún no medida con cohortes).<br>
**Prerrequisitos:** Conocer criterios de aceptación y evidencia reproducible.<br>
**Objetivo:** Definir un test común para hallazgo y remediación.

## Preparación

Lee `../../src/REGLAS.es.md`. El perfil Compose exclusivo es `purple-01`. Desde la raíz ejecuta `src\scripts\iniciar-laboratorio.ps1 -Equipo purple -Numero 01`. El lanzador detiene otros servicios de este proyecto antes de iniciar este reto. Objetivo didáctico: `http://127.0.0.1:8080`. Referencia endurecida: `http://127.0.0.1:8081`. Detén el reto con `src\scripts\detener-laboratorio.ps1`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Acordar entre equipos resultado observado, señal esperada y evidencia de cierre.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
