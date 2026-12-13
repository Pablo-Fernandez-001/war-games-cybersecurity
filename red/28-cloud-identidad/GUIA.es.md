# 28 — Assessment de identidad cloud

**English:** [English version](GUIA.md)

**Equipo:** Red Team autorizado.<br>
**Dificultad del reto:** D3 — Práctico: varios pasos independientes y resolución de problemas.<br>
**Profundidad profesional demostrada:** T1 — Muestra de trabajo: análisis acotado; la operación completa no se demuestra.<br>
**Ruta de certificación orientativa:** CREST CCRTS, OffSec OSEP/PEN-300 y cursos Black Hat Training con examen opcional cuando se ofrezca; Red 00–29 es complemento, no preparación completa. Consulta `src\CERTIFICACIONES.es.md`; no es equivalencia oficial.<br>
**Foco orientativo del reto:** Temas de identidad cloud de rutas avanzadas; revisión sintética, sin APIs ni cuentas cloud reales.<br>

**Tiempo estimado:** 90 min (estimación, aún no medida con cohortes).<br>
**Prerrequisitos:** Leer auditoría IAM sintética y razonar sobre mínimo privilegio.<br>
**Objetivo:** Revisar una secuencia sintética de cambios de permisos y aprobaciones sin acceder a proveedores cloud.

## Preparación

Lee `../../src/REGLAS.es.md`. Este reto es offline/tabletop: no necesita contenedor ni consume recursos de Docker. Realiza únicamente el análisis del artefacto indicado. Artefacto: `../../src/laboratorio/cert-prep/evidence/cloud-identity-events.jsonl`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Correlaciona `cloud-identity-events.jsonl` por principal, tiempo y ticket; redacta el hallazgo de privilegio y la evidencia que falta.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
