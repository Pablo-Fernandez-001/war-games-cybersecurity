# 02 — Cabeceras y hardening

**English:** [English version](GUIA.md)

**Equipo:** Blue Team defensivo.<br>
**Dificultad del reto:** D1 — Guiado: operación conocida con pasos explícitos.<br>
**Profundidad profesional demostrada:** T0 — Exposición: reconocimiento o lectura guiada.<br>
**Ruta de certificación orientativa:** GIAC GSE como ruta experta amplia; GCFA/GCIA como especializaciones defensivas y cursos Black Hat Training pertinentes; Blue 00–29 aporta práctica parcial. Consulta `src\CERTIFICACIONES.es.md`; no es equivalencia oficial.<br>

**Tiempo estimado:** 20 min (estimación, aún no medida con cohortes).<br>
**Prerrequisitos:** Conocer propósito de cabeceras HTTP.<br>
**Objetivo:** Verificar controles de una respuesta web local.

## Preparación

Lee `../../src/REGLAS.es.md`. El perfil Compose exclusivo es `blue-02`. Desde la raíz ejecuta `src\scripts\iniciar-laboratorio.ps1 -Equipo blue -Numero 02`. El lanzador detiene otros servicios de este proyecto antes de iniciar este reto. Referencia endurecida: `http://127.0.0.1:8081`. Detén el reto con `src\scripts\detener-laboratorio.ps1`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Inspecciona la respuesta endurecida en `127.0.0.1:8081` y anota cabeceras presentes.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
