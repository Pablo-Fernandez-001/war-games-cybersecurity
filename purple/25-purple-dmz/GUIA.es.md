# 25 — Purple: validación independiente de DMZ

**English:** [English version](GUIA.md)

**Equipo:** Purple Team de validación.<br>
**Dificultad del reto:** D4 — Avanzado: varios componentes, evidencia ambigua y decisiones con impacto.<br>
**Profundidad profesional demostrada:** T3 — Integrado: evidencia entre sistemas/roles, handoff, remediación y retest independiente.<br>
**Ruta de certificación orientativa:** MITRE ATT&CK Defender Purple Teaming Methodology y validación cruzada Red/Blue; Purple 00–29 aporta práctica metodológica, no equivalencia. Consulta `src\CERTIFICACIONES.es.md`; no es equivalencia oficial.<br>
**Foco orientativo del reto:** MITRE ATT&CK Defender Purple Teaming: prueba, señal, control corregido y retest.<br>

**Tiempo estimado:** 180 min (estimación, aún no medida con cohortes).<br>
**Prerrequisitos:** Conocer redes Docker internas, HTTP y controles de autorización.<br>
**Objetivo:** Validar topología DMZ, detección y control de autorización con evidencia desde ambos extremos.

## Preparación

Lee `../../src/REGLAS.es.md`. El perfil Compose exclusivo es `purple-25`. Desde la raíz ejecuta `src\scripts\iniciar-laboratorio.ps1 -Equipo purple -Numero 25`. El lanzador detiene otros servicios de este proyecto antes de iniciar este reto. Gateway de práctica de la DMZ: `http://127.0.0.1:8084`; la API backend no publica puertos. Gateway endurecido: `http://127.0.0.1:8085`; la API backend no publica puertos. Detén el reto con `src\scripts\detener-laboratorio.ps1`. Artefacto: `../../src/laboratorio/dmz-range/README.es.md`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Inicia purple-25; ejecuta `verify_matrix.py --mode full`, captura los logs sintéticos, define criterio de detección y comprueba la referencia con acceso propio y cruzado.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
