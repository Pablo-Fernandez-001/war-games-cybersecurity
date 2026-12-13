# 25 — Detección en DMZ segmentada

**English:** [English version](GUIA.md)

**Equipo:** Blue Team defensivo.<br>
**Dificultad del reto:** D4 — Avanzado: varios componentes, evidencia ambigua y decisiones con impacto.<br>
**Profundidad profesional demostrada:** T2 — Operativo local: tarea ejecutable con resultado y verificación reproducibles.<br>
**Ruta de certificación orientativa:** GIAC GSE como ruta experta amplia; GCFA/GCIA como especializaciones defensivas y cursos Black Hat Training pertinentes; Blue 00–29 aporta práctica parcial. Consulta `src\CERTIFICACIONES.es.md`; no es equivalencia oficial.<br>
**Foco orientativo del reto:** GSE/GCIA: correlación de telemetría y respuesta en servicios locales segmentados.<br>

**Tiempo estimado:** 120 min (estimación, aún no medida con cohortes).<br>
**Prerrequisitos:** Leer logs de servicios y correlacionar trace_id entre gateway y API.<br>
**Objetivo:** Correlacionar eventos de gateway y API en una topología local con práctica y referencia endurecida.

## Preparación

Lee `../../src/REGLAS.es.md`. El perfil Compose exclusivo es `blue-25`. Desde la raíz ejecuta `src\scripts\iniciar-laboratorio.ps1 -Equipo blue -Numero 25`. El lanzador detiene otros servicios de este proyecto antes de iniciar este reto. Gateway de práctica de la DMZ: `http://127.0.0.1:8084`; la API backend no publica puertos. Gateway endurecido: `http://127.0.0.1:8085`; la API backend no publica puertos. Detén el reto con `src\scripts\detener-laboratorio.ps1`. Artefacto: `../../src/laboratorio/dmz-range/README.es.md`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Inicia blue-25; ejecuta la matriz fija `--mode full`, revisa `docker compose logs dmz-gateway-practice dmz-api-practice dmz-gateway-reference dmz-api-reference` y correlaciona `trace_id`, decisión y zona.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
