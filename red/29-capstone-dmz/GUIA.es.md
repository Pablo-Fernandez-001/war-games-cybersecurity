# 29 — Capstone Red: DMZ, evidencia y retest

**English:** [English version](GUIA.md)

**Equipo:** Red Team autorizado.<br>
**Dificultad del reto:** D4 — Avanzado: varios componentes, evidencia ambigua y decisiones con impacto.<br>
**Profundidad profesional demostrada:** T3 — Integrado: evidencia entre sistemas/roles, handoff, remediación y retest independiente.<br>
**Ruta de certificación orientativa:** CREST CCRTS, OffSec OSEP/PEN-300 y cursos Black Hat Training con examen opcional cuando se ofrezca; Red 00–29 es complemento, no preparación completa. Consulta `src\CERTIFICACIONES.es.md`; no es equivalencia oficial.<br>
**Foco orientativo del reto:** CCRTS/OSEP: metodología de assessment y reporte integrado; no replica objetivos ni exámenes.<br>

**Tiempo estimado:** 240 min (estimación, aún no medida con cohortes).<br>
**Prerrequisitos:** Completar Red/Blue/Purple 25–28 y producir evidencia, handoff y retest local.<br>
**Objetivo:** Completar un assessment acotado en una topología multi-zona con hallazgo, comunicación y retest controlado.

## Preparación

Lee `../../src/REGLAS.es.md`. El perfil Compose exclusivo es `red-29`. Desde la raíz ejecuta `src\scripts\iniciar-laboratorio.ps1 -Equipo red -Numero 29`. El lanzador detiene otros servicios de este proyecto antes de iniciar este reto. Gateway de práctica de la DMZ: `http://127.0.0.1:8084`; la API backend no publica puertos. Gateway endurecido: `http://127.0.0.1:8085`; la API backend no publica puertos. Detén el reto con `src\scripts\detener-laboratorio.ps1`. Artefacto: `../../src/laboratorio/dmz-range/README.es.md`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Inicia red-29, ejecuta la matriz `--mode full`, correlaciona solo los logs del perfil elegido y entrega el hallazgo a Blue 29 y Purple 29 para decisión y retest.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
