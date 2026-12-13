# 17 — Ajuste de alertas

**Equipo:** Blue Team defensivo.  
**Dificultad del reto:** D2 — Aplicado: evidencia acotada y alternativas limitadas.  
**Profundidad profesional demostrada:** T1 — Muestra de trabajo: análisis acotado; la operación completa no se demuestra.  
**Ruta de certificación orientativa:** GIAC GSE como ruta experta amplia; GCFA/GCIA como especializaciones defensivas y cursos Black Hat Training pertinentes; Blue 00–29 aporta práctica parcial. Consulta `src\CERTIFICACIONES.md`; no es equivalencia oficial.  

**Tiempo estimado:** 30 min (estimación, aún no medida con cohortes).  
**Prerrequisitos:** Conocer alertas, línea base y falsos positivos.  
**Objetivo:** Reducir falsos positivos con casos benignos sintéticos.

## Preparación

Lee `../../src/REGLAS.md`. Este reto es offline/tabletop: no necesita contenedor ni consume recursos de Docker. Realiza únicamente el análisis del artefacto indicado. Artefacto: `../../src/laboratorio/blue/data/events.jsonl`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Añade un control benigno a la hipótesis de detección y evalúa su efecto.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
