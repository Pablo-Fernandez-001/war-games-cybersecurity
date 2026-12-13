# 27 — Revisión de postura Kubernetes

**Equipo:** Red Team autorizado.  
**Dificultad del reto:** D4 — Avanzado: varios componentes, evidencia ambigua y decisiones con impacto.  
**Profundidad profesional demostrada:** T1 — Muestra de trabajo: análisis acotado; la operación completa no se demuestra.  
**Ruta de certificación orientativa:** CREST CCRTS, OffSec OSEP/PEN-300 y cursos Black Hat Training con examen opcional cuando se ofrezca; Red 00–29 es complemento, no preparación completa. Consulta `src\CERTIFICACIONES.md`; no es equivalencia oficial.  
**Foco orientativo del reto:** Temas de hardening Kubernetes y contenedores de Black Hat Training; análisis defensivo, no operación sobre clústeres.  

**Tiempo estimado:** 90 min (estimación, aún no medida con cohortes).  
**Prerrequisitos:** Comprender workloads, RBAC, identidades y políticas de red Kubernetes.  
**Objetivo:** Analizar configuración y eventos sintéticos de clúster para priorizar controles de identidad, workload y red.

## Preparación

Lee `../../src/REGLAS.md`. Este reto es offline/tabletop: no necesita contenedor ni consume recursos de Docker. Realiza únicamente el análisis del artefacto indicado. Artefacto: `../../src/laboratorio/cert-prep/evidence/kubernetes-audit.jsonl`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Revisa `kubernetes-audit.jsonl`; clasifica exposición de permisos, token montado, imagen sin firma y ausencia de política por impacto y evidencia.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
