# 27 — Hunt de identidad cloud

**English:** [English version](GUIA.md)

**Equipo:** Blue Team defensivo.<br>
**Dificultad del reto:** D4 — Avanzado: varios componentes, evidencia ambigua y decisiones con impacto.<br>
**Profundidad profesional demostrada:** T1 — Muestra de trabajo: análisis acotado; la operación completa no se demuestra.<br>
**Ruta de certificación orientativa:** GIAC GSE como ruta experta amplia; GCFA/GCIA como especializaciones defensivas y cursos Black Hat Training pertinentes; Blue 00–29 aporta práctica parcial. Consulta `src\CERTIFICACIONES.es.md`; no es equivalencia oficial.<br>
**Foco orientativo del reto:** GSE/GCIH/GCFA: investigación de cambios de identidad y aprobación en registros sintéticos.<br>

**Tiempo estimado:** 90 min (estimación, aún no medida con cohortes).<br>
**Prerrequisitos:** Conocer IAM, aprobaciones y eventos cloud estructurados.<br>
**Objetivo:** Detectar cambios de privilegio y brechas de aprobación a partir de eventos cloud ficticios.

## Preparación

Lee `../../src/REGLAS.es.md`. Este reto es offline/tabletop: no necesita contenedor ni consume recursos de Docker. Realiza únicamente el análisis del artefacto indicado. Artefacto: `../../src/laboratorio/cert-prep/evidence/cloud-identity-events.jsonl`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Agrupa `cloud-identity-events.jsonl` por principal; compara permisos previos/posteriores, ventana temporal y ticket de cambio.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
