# 11 — DNS: análisis de registros

**Equipo:** Red Team autorizado.  
**Dificultad del reto:** D2 — Aplicado: evidencia acotada y alternativas limitadas.  
**Profundidad profesional demostrada:** T1 — Muestra de trabajo: análisis acotado; la operación completa no se demuestra.  
**Ruta de certificación orientativa:** CREST CCRTS, OffSec OSEP/PEN-300 y cursos Black Hat Training con examen opcional cuando se ofrezca; Red 00–29 es complemento, no preparación completa. Consulta `src\CERTIFICACIONES.md`; no es equivalencia oficial.  

**Tiempo estimado:** 20 min (estimación, aún no medida con cohortes).  
**Prerrequisitos:** Leer tablas de eventos y marcas de tiempo.  
**Objetivo:** Interpretar registros DNS sintéticos offline.

## Preparación

Lee `../../src/REGLAS.md`. Este reto es offline/tabletop: no necesita contenedor ni consume recursos de Docker. Realiza únicamente el análisis del artefacto indicado. Artefacto: `../../src/laboratorio/sintetico/dns/queries.csv`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Agrupa las consultas por nombre y cliente en la muestra DNS; identifica repetición temporal y separa dato observado de hipótesis.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
