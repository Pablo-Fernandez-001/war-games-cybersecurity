# 24 — Assessment integrado con handoff

**English:** [English version](GUIA.md)

**Equipo:** Red Team autorizado.<br>
**Dificultad del reto:** D4 — Avanzado: varios componentes, evidencia ambigua y decisiones con impacto.<br>
**Profundidad profesional demostrada:** T3 — Integrado: evidencia entre sistemas/roles, handoff, remediación y retest independiente.<br>
**Ruta de certificación orientativa:** CREST CCRTS, OffSec OSEP/PEN-300 y cursos Black Hat Training con examen opcional cuando se ofrezca; Red 00–29 es complemento, no preparación completa. Consulta `src\CERTIFICACIONES.es.md`; no es equivalencia oficial.<br>

**Tiempo estimado:** 240 min (estimación, aún no medida con cohortes).<br>
**Prerrequisitos:** Completar Red/Blue/Purple 21–23 y producir evidencia reproducible.<br>
**Objetivo:** Integrar alcance, evidencia web/API, incertidumbre y coordinación de retest en un ejercicio local.

## Preparación

Lee `../../src/REGLAS.es.md`. El perfil Compose exclusivo es `red-24`. Desde la raíz ejecuta `src\scripts\iniciar-laboratorio.ps1 -Equipo red -Numero 24`. El lanzador detiene otros servicios de este proyecto antes de iniciar este reto. Objetivo didáctico: `http://127.0.0.1:8080`. API de práctica: `http://127.0.0.1:8082`. Detén el reto con `src\scripts\detener-laboratorio.ps1`. Artefacto: `../../src/laboratorio/cert-prep/README.es.md`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. En red-24 ejecuta `python src\laboratorio\cert-prep\verify_controls.py --practice`, correlaciona sus trazas con el paquete sintético y redacta un hallazgo reproducible; entrega el caso a Blue 24 y completa el retest Purple 24 contra los servicios corregidos.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
