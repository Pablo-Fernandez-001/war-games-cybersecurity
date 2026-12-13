# 27 — Purple: ciclo de identidad cloud

**English:** [English version](GUIA.md)

**Equipo:** Purple Team de validación.<br>
**Dificultad del reto:** D4 — Avanzado: varios componentes, evidencia ambigua y decisiones con impacto.<br>
**Profundidad profesional demostrada:** T1 — Muestra de trabajo: análisis acotado; la operación completa no se demuestra.<br>
**Ruta de certificación orientativa:** MITRE ATT&CK Defender Purple Teaming Methodology y validación cruzada Red/Blue; Purple 00–29 aporta práctica metodológica, no equivalencia. Consulta `src\CERTIFICACIONES.es.md`; no es equivalencia oficial.<br>
**Foco orientativo del reto:** MITRE Purple: alinear cambio IAM, aprobación, detección y verificación.<br>

**Tiempo estimado:** 90 min (estimación, aún no medida con cohortes).<br>
**Prerrequisitos:** Conocer control de cambios, mínimo privilegio y auditoría IAM.<br>
**Objetivo:** Alinear cambio de permisos, aprobación, detección y retest sobre un escenario cloud totalmente sintético.

## Preparación

Lee `../../src/REGLAS.es.md`. Este reto es offline/tabletop: no necesita contenedor ni consume recursos de Docker. Realiza únicamente el análisis del artefacto indicado. Artefacto: `../../src/laboratorio/cert-prep/evidence/cloud-identity-events.jsonl`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Contrasta `cloud-identity-events.jsonl` con la política de aprobación; crea un test que acepte el cambio acotado y rechace el alcance tenant sin ticket.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
