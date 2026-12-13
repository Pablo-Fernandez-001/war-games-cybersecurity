# 20 — Parser de telemetría ruidosa

**English:** [English version](GUIA.md)

**Equipo:** Blue Team defensivo.<br>
**Dificultad del reto:** D3 — Práctico: varios pasos independientes y resolución de problemas.<br>
**Profundidad profesional demostrada:** T2 — Operativo local: tarea ejecutable con resultado y verificación reproducibles.<br>
**Ruta de certificación orientativa:** GIAC GSE como ruta experta amplia; GCFA/GCIA como especializaciones defensivas y cursos Black Hat Training pertinentes; Blue 00–29 aporta práctica parcial. Consulta `src\CERTIFICACIONES.es.md`; no es equivalencia oficial.<br>

**Tiempo estimado:** 150 min (estimación, aún no medida con cohortes).<br>
**Prerrequisitos:** Python básico, JSON, timestamps y lectura de tests unitarios.<br>
**Objetivo:** Implementar un parser reproducible que normalice timestamps y descarte o aísle eventos malformados y duplicados.

## Preparación

Lee `../../src/REGLAS.es.md`. Este reto es offline/tabletop: no necesita contenedor ni consume recursos de Docker. Realiza únicamente el análisis del artefacto indicado. Artefacto: `data/events.jsonl`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Desde `blue/20-parser-eventos`, completa `starter.py` y ejecuta `python -m unittest discover -s tests -v`; conserva trazabilidad de descartes, compara controles y justifica los resultados.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
