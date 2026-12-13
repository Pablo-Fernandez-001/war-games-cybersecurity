# 22 — Paquete de evidencia contradictoria

**Equipo:** Red Team autorizado.  
**Dificultad del reto:** D4 — Avanzado: varios componentes, evidencia ambigua y decisiones con impacto.  
**Profundidad profesional demostrada:** T1 — Muestra de trabajo: análisis acotado; la operación completa no se demuestra.  
**Ruta de certificación orientativa:** CREST CCRTS, OffSec OSEP/PEN-300 y cursos Black Hat Training con examen opcional cuando se ofrezca; Red 00–29 es complemento, no preparación completa. Consulta `src\CERTIFICACIONES.md`; no es equivalencia oficial.  

**Tiempo estimado:** 120 min (estimación, aún no medida con cohortes).  
**Prerrequisitos:** Leer JSONL/CSV, normalizar tiempos y razonar sobre alcance y versiones.  
**Objetivo:** Analizar evidencia de varios servicios con timestamps, versiones y trazas parcialmente inconsistentes.

## Preparación

Lee `../../src/REGLAS.md`. Este reto es offline/tabletop: no necesita contenedor ni consume recursos de Docker. Realiza únicamente el análisis del artefacto indicado. Artefacto: `../../src/laboratorio/cert-prep/evidence`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Revisa `scope.json`, `web-events.jsonl`, `api-events.jsonl` y `flows.csv`; separa observación, hipótesis y datos que no pueden correlacionarse. Entrega solo un informe analítico, sin probar ni corregir servicios.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
