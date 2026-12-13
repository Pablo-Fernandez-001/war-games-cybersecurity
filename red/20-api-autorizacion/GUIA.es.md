# 20 — Matriz de autorización de API local

**English:** [English version](GUIA.md)

**Equipo:** Red Team autorizado.<br>
**Dificultad del reto:** D2 — Aplicado: evidencia acotada y alternativas limitadas.<br>
**Profundidad profesional demostrada:** T2 — Operativo local: tarea ejecutable con resultado y verificación reproducibles.<br>
**Ruta de certificación orientativa:** CREST CCRTS, OffSec OSEP/PEN-300 y cursos Black Hat Training con examen opcional cuando se ofrezca; Red 00–29 es complemento, no preparación completa. Consulta `src\CERTIFICACIONES.es.md`; no es equivalencia oficial.<br>

**Tiempo estimado:** 90 min (estimación, aún no medida con cohortes).<br>
**Prerrequisitos:** Conocer HTTP, autenticación de laboratorio y criterios básicos de autorización.<br>
**Objetivo:** Verificar cuatro decisiones de autorización en un objetivo local con identidades y registros ficticios.

## Preparación

Lee `../../src/REGLAS.es.md`. El perfil Compose exclusivo es `red-20`. Desde la raíz ejecuta `src\scripts\iniciar-laboratorio.ps1 -Equipo red -Numero 20`. El lanzador detiene otros servicios de este proyecto antes de iniciar este reto. API de práctica: `http://127.0.0.1:8082`. Detén el reto con `src\scripts\detener-laboratorio.ps1`. Artefacto: `../../src/laboratorio/api-lab/README.es.md`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Ejecuta `python src\laboratorio\api-lab\check_matrix.py`; clasifica cada respuesta con la matriz de acceso y documenta solo evidencia sintética. El código de salida distinto de cero es esperado si detecta el caso cruzado.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
