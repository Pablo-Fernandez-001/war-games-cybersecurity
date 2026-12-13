# 29 — Capstone Blue: incidente en DMZ

**English:** [English version](GUIA.md)

**Equipo:** Blue Team defensivo.<br>
**Dificultad del reto:** D4 — Avanzado: varios componentes, evidencia ambigua y decisiones con impacto.<br>
**Profundidad profesional demostrada:** T3 — Integrado: evidencia entre sistemas/roles, handoff, remediación y retest independiente.<br>
**Ruta de certificación orientativa:** GIAC GSE como ruta experta amplia; GCFA/GCIA como especializaciones defensivas y cursos Black Hat Training pertinentes; Blue 00–29 aporta práctica parcial. Consulta `src\CERTIFICACIONES.es.md`; no es equivalencia oficial.<br>
**Foco orientativo del reto:** GSE/GCFA/GCIH: investigación multifuente, handoff y cierre verificable.<br>

**Tiempo estimado:** 240 min (estimación, aún no medida con cohortes).<br>
**Prerrequisitos:** Completar Red/Blue/Purple 25–28 y cerrar un caso multi-zona verificable.<br>
**Objetivo:** Conducir triage, correlación, handoff y retest en una aplicación multi-zona aislada.

## Preparación

Lee `../../src/REGLAS.es.md`. El perfil Compose exclusivo es `blue-29`. Desde la raíz ejecuta `src\scripts\iniciar-laboratorio.ps1 -Equipo blue -Numero 29`. El lanzador detiene otros servicios de este proyecto antes de iniciar este reto. Gateway de práctica de la DMZ: `http://127.0.0.1:8084`; la API backend no publica puertos. Gateway endurecido: `http://127.0.0.1:8085`; la API backend no publica puertos. Detén el reto con `src\scripts\detener-laboratorio.ps1`. Artefacto: `../../src/laboratorio/dmz-range/README.es.md`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Inicia blue-29; ejecuta `verify_matrix.py --mode full`, correlaciona los logs por trace_id y entrega a Purple 29 una recomendación de control con criterio de cierre.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
