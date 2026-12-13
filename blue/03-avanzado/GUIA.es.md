# 03 — Calidad de eventos

**English:** [English version](GUIA.md)

**Equipo:** Blue Team defensivo.<br>
**Dificultad del reto:** D2 — Aplicado: evidencia acotada y alternativas limitadas.<br>
**Profundidad profesional demostrada:** T1 — Muestra de trabajo: análisis acotado; la operación completa no se demuestra.<br>
**Ruta de certificación orientativa:** GIAC GSE como ruta experta amplia; GCFA/GCIA como especializaciones defensivas y cursos Black Hat Training pertinentes; Blue 00–29 aporta práctica parcial. Consulta `src\CERTIFICACIONES.es.md`; no es equivalencia oficial.<br>

**Tiempo estimado:** 25 min (estimación, aún no medida con cohortes).<br>
**Prerrequisitos:** Comprender JSON y campos obligatorios de un evento.<br>
**Objetivo:** Validar integridad básica de logs estructurados.

## Preparación

Lee `../../src/REGLAS.es.md`. El perfil Compose exclusivo es `blue-03`. Desde la raíz ejecuta `src\scripts\iniciar-laboratorio.ps1 -Equipo blue -Numero 03`. El lanzador detiene otros servicios de este proyecto antes de iniciar este reto. El analizador es de una sola ejecución y termina al mostrar el resultado. Detén el reto con `src\scripts\detener-laboratorio.ps1`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Revisa el JSONL, identifica campos ausentes y propone validación sin almacenar secretos.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
