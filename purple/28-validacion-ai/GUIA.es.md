# 28 — Validación Purple de controles AI

**English:** [English version](GUIA.md)

**Equipo:** Purple Team de validación.<br>
**Dificultad del reto:** D3 — Práctico: varios pasos independientes y resolución de problemas.<br>
**Profundidad profesional demostrada:** T1 — Muestra de trabajo: análisis acotado; la operación completa no se demuestra.<br>
**Ruta de certificación orientativa:** MITRE ATT&CK Defender Purple Teaming Methodology y validación cruzada Red/Blue; Purple 00–29 aporta práctica metodológica, no equivalencia. Consulta `src\CERTIFICACIONES.es.md`; no es equivalencia oficial.<br>
**Foco orientativo del reto:** MITRE Purple: validar controles y telemetría de servicio AI; no certificación AI.<br>

**Tiempo estimado:** 75 min (estimación, aún no medida con cohortes).<br>
**Prerrequisitos:** Conocer límites de confianza, autorización y privacidad en aplicaciones AI.<br>
**Objetivo:** Validar aislamiento de tenant, autorización de herramientas y minimización de datos mediante eventos sintéticos.

## Preparación

Lee `../../src/REGLAS.es.md`. Este reto es offline/tabletop: no necesita contenedor ni consume recursos de Docker. Realiza únicamente el análisis del artefacto indicado. Artefacto: `../../src/laboratorio/cert-prep/evidence/ai-service-events.jsonl`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Revisa `ai-service-events.jsonl`; define casos positivos/negativos para scope, tool authorization, redacción y escalamiento humano.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
