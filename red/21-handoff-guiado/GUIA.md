# 21 — Handoff guiado de un hallazgo

**Equipo:** Red Team autorizado.  
**Dificultad del reto:** D1 — Guiado: operación conocida con pasos explícitos.  
**Profundidad profesional demostrada:** T3 — Integrado: evidencia entre sistemas/roles, handoff, remediación y retest independiente.  
**Ruta de certificación orientativa:** CREST CCRTS, OffSec OSEP/PEN-300 y cursos Black Hat Training con examen opcional cuando se ofrezca; Red 00–29 es complemento, no preparación completa. Consulta `src\CERTIFICACIONES.md`; no es equivalencia oficial.  

**Tiempo estimado:** 45 min (estimación, aún no medida con cohortes).  
**Prerrequisitos:** Completar Red 20 y conocer el formato de handoff.  
**Objetivo:** Completar un ciclo autorizado con pasos explícitos, desde la prueba conocida hasta el retest.

## Preparación

Lee `../../src/REGLAS.md`. El perfil Compose exclusivo es `red-21`. Desde la raíz ejecuta `src\scripts\iniciar-laboratorio.ps1 -Equipo red -Numero 21`. El lanzador detiene otros servicios de este proyecto antes de iniciar este reto. API de práctica: `http://127.0.0.1:8082`. Detén el reto con `src\scripts\detener-laboratorio.ps1`. Artefacto: `../../src/laboratorio/api-lab/README.md`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Ejecuta la matriz fija de Red 20, entrega al equipo Blue el estado cruzado observado y usa Purple 21 para verificar el rechazo y la lectura propietaria. No cambies el alcance ni los casos.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
