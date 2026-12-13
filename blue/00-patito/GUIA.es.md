# 00 — Patito: triage de eventos

**English:** [English version](GUIA.md)

**Equipo:** Blue Team defensivo.<br>
**Dificultad del reto:** D1 — Guiado: operación conocida con pasos explícitos.<br>
**Profundidad profesional demostrada:** T0 — Exposición: reconocimiento o lectura guiada.<br>
**Ruta de certificación orientativa:** GIAC GSE como ruta experta amplia; GCFA/GCIA como especializaciones defensivas y cursos Black Hat Training pertinentes; Blue 00–29 aporta práctica parcial. Consulta `src\CERTIFICACIONES.es.md`; no es equivalencia oficial.<br>

**Tiempo estimado:** 15 min (estimación, aún no medida con cohortes).<br>
**Prerrequisitos:** Ninguno; seguir los pasos del README.<br>
**Objetivo:** Leer eventos sintéticos y separar alerta de incidente confirmado.

## Preparación

Lee `../../src/REGLAS.es.md`. El perfil Compose exclusivo es `blue-00`. Desde la raíz ejecuta `src\scripts\iniciar-laboratorio.ps1 -Equipo blue -Numero 00`. El lanzador detiene otros servicios de este proyecto antes de iniciar este reto. El analizador es de una sola ejecución y termina al mostrar el resultado. Detén el reto con `src\scripts\detener-laboratorio.ps1`. Artefacto: `../../src/laboratorio/blue/data/events.jsonl`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Ejecuta el analizador local y verifica el recuento y la etiqueta `SYNTHETIC`.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
