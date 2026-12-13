# 17 — Manejo de secretos

**English:** [English version](GUIA.md)

**Equipo:** Red Team autorizado.<br>
**Dificultad del reto:** D1 — Guiado: operación conocida con pasos explícitos.<br>
**Profundidad profesional demostrada:** T0 — Exposición: reconocimiento o lectura guiada.<br>
**Ruta de certificación orientativa:** CREST CCRTS, OffSec OSEP/PEN-300 y cursos Black Hat Training con examen opcional cuando se ofrezca; Red 00–29 es complemento, no preparación completa. Consulta `src\CERTIFICACIONES.es.md`; no es equivalencia oficial.<br>

**Tiempo estimado:** 25 min (estimación, aún no medida con cohortes).<br>
**Prerrequisitos:** Distinguir secretos, datos públicos y logs.<br>
**Objetivo:** Identificar valores ficticios y diseñar un flujo de manejo seguro.

## Preparación

Lee `../../src/REGLAS.es.md`. Este reto es offline/tabletop: no necesita contenedor ni consume recursos de Docker. Realiza únicamente el análisis del artefacto indicado. Artefacto: `../../src/laboratorio/sintetico/datos/records.jsonl`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Clasifica los campos marcados `SYNTHETIC`; propone rotación y eliminación para un caso hipotético.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
