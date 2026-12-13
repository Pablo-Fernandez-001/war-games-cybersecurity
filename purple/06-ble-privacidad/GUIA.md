# 06 — BLE y privacidad

**Equipo:** Purple Team de validación.  
**Dificultad del reto:** D2 — Aplicado: evidencia acotada y alternativas limitadas.  
**Profundidad profesional demostrada:** T1 — Muestra de trabajo: análisis acotado; la operación completa no se demuestra.  
**Ruta de certificación orientativa:** MITRE ATT&CK Defender Purple Teaming Methodology y validación cruzada Red/Blue; Purple 00–29 aporta práctica metodológica, no equivalencia. Consulta `src\CERTIFICACIONES.md`; no es equivalencia oficial.  

**Tiempo estimado:** 20 min (estimación, aún no medida con cohortes).  
**Prerrequisitos:** Conocer UUID, RSSI y límites de inferencia.  
**Objetivo:** Validar interpretación prudente de registros BLE.

## Preparación

Lee `../../src/REGLAS.md`. Este reto es offline/tabletop: no necesita contenedor ni consume recursos de Docker. Realiza únicamente el análisis del artefacto indicado. Artefacto: `../../src/laboratorio/sintetico/bluetooth/anuncios.jsonl`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Contrasta la interpretación Red y Blue de UUID, RSSI y origen.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
