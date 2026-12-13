# 24 — Capstone D4/T3: evaluación y retest

**English:** [English version](GUIA.md)

**Equipo:** Purple Team de validación.<br>
**Dificultad del reto:** D4 — Avanzado: varios componentes, evidencia ambigua y decisiones con impacto.<br>
**Profundidad profesional demostrada:** T3 — Integrado: evidencia entre sistemas/roles, handoff, remediación y retest independiente.<br>
**Ruta de certificación orientativa:** MITRE ATT&CK Defender Purple Teaming Methodology y validación cruzada Red/Blue; Purple 00–29 aporta práctica metodológica, no equivalencia. Consulta `src\CERTIFICACIONES.es.md`; no es equivalencia oficial.<br>

**Tiempo estimado:** 240 min (estimación, aún no medida con cohortes).<br>
**Prerrequisitos:** Completar Red/Blue/Purple 21–23 y validar retest independiente.<br>
**Objetivo:** Integrar Red, Blue y Purple en una evaluación local con evidencia ambigua, mitigación y retest independiente.

## Preparación

Lee `../../src/REGLAS.es.md`. El perfil Compose exclusivo es `purple-24`. Desde la raíz ejecuta `src\scripts\iniciar-laboratorio.ps1 -Equipo purple -Numero 24`. El lanzador detiene otros servicios de este proyecto antes de iniciar este reto. Objetivo didáctico: `http://127.0.0.1:8080`. Referencia endurecida: `http://127.0.0.1:8081`. API de práctica: `http://127.0.0.1:8082`. API de referencia corregida: `http://127.0.0.1:8083`. Detén el reto con `src\scripts\detener-laboratorio.ps1`. Artefacto: `../../src/laboratorio/cert-prep/README.es.md`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Completa `starter.py` para que solo el propietario pueda leer un registro; desde `purple/24-capstone-integrado` ejecuta `python -m unittest discover -s tests -v`; corre las matrices fijas de Red 24 y Purple 24, procesa el paquete con Blue 23, registra el handoff y verifica criterios positivos/negativos; entrega informe técnico y resumen ejecutivo.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
