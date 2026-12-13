# 23 — Verificación multipunto local

**English:** [English version](GUIA.md)

**Equipo:** Red Team autorizado.<br>
**Dificultad del reto:** D3 — Práctico: varios pasos independientes y resolución de problemas.<br>
**Profundidad profesional demostrada:** T2 — Operativo local: tarea ejecutable con resultado y verificación reproducibles.<br>
**Ruta de certificación orientativa:** CREST CCRTS, OffSec OSEP/PEN-300 y cursos Black Hat Training con examen opcional cuando se ofrezca; Red 00–29 es complemento, no preparación completa. Consulta `src\CERTIFICACIONES.es.md`; no es equivalencia oficial.<br>

**Tiempo estimado:** 90 min (estimación, aún no medida con cohortes).<br>
**Prerrequisitos:** Python básico y HTTP; ejecutar pruebas solo en loopback.<br>
**Objetivo:** Ejecutar pruebas fijas en dos servicios locales y evaluar el resultado sin ampliar el alcance.

## Preparación

Lee `../../src/REGLAS.es.md`. El perfil Compose exclusivo es `red-23`. Desde la raíz ejecuta `src\scripts\iniciar-laboratorio.ps1 -Equipo red -Numero 23`. El lanzador detiene otros servicios de este proyecto antes de iniciar este reto. Objetivo didáctico: `http://127.0.0.1:8080`. API de práctica: `http://127.0.0.1:8082`. Detén el reto con `src\scripts\detener-laboratorio.ps1`. Artefacto: `../../src/laboratorio/cert-prep/README.es.md`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Inicia el perfil red-23 y ejecuta `python src\laboratorio\cert-prep\verify_controls.py --practice`; compara la ruta web conocida y la matriz API con el criterio de aceptación.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
