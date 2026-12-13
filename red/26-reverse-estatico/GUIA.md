# 26 — CTF original: análisis estático benigno

**Equipo:** Red Team autorizado.  
**Dificultad del reto:** D3 — Práctico: varios pasos independientes y resolución de problemas.  
**Profundidad profesional demostrada:** T1 — Muestra de trabajo: análisis acotado; la operación completa no se demuestra.  
**Ruta de certificación orientativa:** CREST CCRTS, OffSec OSEP/PEN-300 y cursos Black Hat Training con examen opcional cuando se ofrezca; Red 00–29 es complemento, no preparación completa. Consulta `src\CERTIFICACIONES.md`; no es equivalencia oficial.  
**Foco orientativo del reto:** Análisis estático y formato CTF original; fundamento transferible, sin equivalencia de examen.  

**Tiempo estimado:** 75 min (estimación, aún no medida con cohortes).  
**Prerrequisitos:** Leer assembly x86-64 y razonar sobre flujo de control.  
**Objetivo:** Inferir el flujo de control de una función x86-64 no maliciosa a partir de assembly fuente.

## Preparación

Lee `../../src/REGLAS.md`. Este reto es offline/tabletop: no necesita contenedor ni consume recursos de Docker. Realiza únicamente el análisis del artefacto indicado. Artefacto: `../../src/laboratorio/sintetico/reverse/branching_demo_x86_64.s`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Lee `branching_demo_x86_64.s` sin compilar ni ejecutar; identifica entradas, ramas, retornos y límites de confianza para cada caso.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
