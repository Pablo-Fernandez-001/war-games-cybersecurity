# 03 — Correlación de eventos

**Equipo:** Purple Team de validación.  
**Dificultad del reto:** D2 — Aplicado: evidencia acotada y alternativas limitadas.  
**Profundidad profesional demostrada:** T1 — Muestra de trabajo: análisis acotado; la operación completa no se demuestra.  
**Ruta de certificación orientativa:** MITRE ATT&CK Defender Purple Teaming Methodology y validación cruzada Red/Blue; Purple 00–29 aporta práctica metodológica, no equivalencia. Consulta `src\CERTIFICACIONES.md`; no es equivalencia oficial.  

**Tiempo estimado:** 35 min (estimación, aún no medida con cohortes).  
**Prerrequisitos:** Leer eventos JSONL y evaluar una alerta.  
**Objetivo:** Validar una alerta con evidencia sintética.

## Preparación

Lee `../../src/REGLAS.md`. El perfil Compose exclusivo es `purple-03`. Desde la raíz ejecuta `src\scripts\iniciar-laboratorio.ps1 -Equipo purple -Numero 03`. El lanzador detiene otros servicios de este proyecto antes de iniciar este reto. El analizador es de una sola ejecución y termina al mostrar el resultado. Detén el reto con `src\scripts\detener-laboratorio.ps1`. Artefacto: `../../src/laboratorio/blue/data/events.jsonl`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Contrasta el JSONL, el analizador y la explicación de Red.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
