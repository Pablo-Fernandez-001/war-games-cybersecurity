# 01 — HTTP sin adivinar

**English:** [English version](GUIA.md)

**Equipo:** Red Team autorizado.<br>
**Dificultad del reto:** D1 — Guiado: operación conocida con pasos explícitos.<br>
**Profundidad profesional demostrada:** T0 — Exposición: reconocimiento o lectura guiada.<br>
**Ruta de certificación orientativa:** CREST CCRTS, OffSec OSEP/PEN-300 y cursos Black Hat Training con examen opcional cuando se ofrezca; Red 00–29 es complemento, no preparación completa. Consulta `src\CERTIFICACIONES.es.md`; no es equivalencia oficial.<br>

**Tiempo estimado:** 15 min (estimación, aún no medida con cohortes).<br>
**Prerrequisitos:** Familiaridad básica con navegador y URL.<br>
**Objetivo:** Documentar respuestas de rutas expresamente conocidas.

## Preparación

Lee `../../src/REGLAS.es.md`. El perfil Compose exclusivo es `red-01`. Desde la raíz ejecuta `src\scripts\iniciar-laboratorio.ps1 -Equipo red -Numero 01`. El lanzador detiene otros servicios de este proyecto antes de iniciar este reto. Objetivo didáctico: `http://127.0.0.1:8080`. Detén el reto con `src\scripts\detener-laboratorio.ps1`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Compara `/` y `/health` en el objetivo local; anota método, estado y tipo de contenido.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
