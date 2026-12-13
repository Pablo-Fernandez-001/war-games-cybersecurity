# 26 — Fix-the-Flag original: hardening Kubernetes

**English:** [English version](GUIA.md)

**Equipo:** Purple Team de validación.<br>
**Dificultad del reto:** D3 — Práctico: varios pasos independientes y resolución de problemas.<br>
**Profundidad profesional demostrada:** T1 — Muestra de trabajo: análisis acotado; la operación completa no se demuestra.<br>
**Ruta de certificación orientativa:** MITRE ATT&CK Defender Purple Teaming Methodology y validación cruzada Red/Blue; Purple 00–29 aporta práctica metodológica, no equivalencia. Consulta `src\CERTIFICACIONES.es.md`; no es equivalencia oficial.<br>
**Foco orientativo del reto:** Formato CTF/Fix-the-Flag original inspirado en eventos públicos; hardening, no equivalencia de credencial.<br>

**Tiempo estimado:** 90 min (estimación, aún no medida con cohortes).<br>
**Prerrequisitos:** Conocer manifiestos Kubernetes, RBAC y controles de workload.<br>
**Objetivo:** Convertir una revisión de postura sintética en controles preventivos, evidencia de auditoría y prueba de regresión.

## Preparación

Lee `../../src/REGLAS.es.md`. Este reto es offline/tabletop: no necesita contenedor ni consume recursos de Docker. Realiza únicamente el análisis del artefacto indicado. Artefacto: `../../src/laboratorio/cert-prep/evidence/kubernetes-audit.jsonl`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Usa `kubernetes-audit.jsonl`; propone el manifiesto endurecido y un test de aceptación por cada hallazgo, sin levantar clúster ni copiar retos de terceros.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
