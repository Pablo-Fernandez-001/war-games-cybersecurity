# 25 — Assessment de DMZ multi-zona

**Equipo:** Red Team autorizado.  
**Dificultad del reto:** D4 — Avanzado: varios componentes, evidencia ambigua y decisiones con impacto.  
**Profundidad profesional demostrada:** T2 — Operativo local: tarea ejecutable con resultado y verificación reproducibles.  
**Ruta de certificación orientativa:** CREST CCRTS, OffSec OSEP/PEN-300 y cursos Black Hat Training con examen opcional cuando se ofrezca; Red 00–29 es complemento, no preparación completa. Consulta `src\CERTIFICACIONES.md`; no es equivalencia oficial.  
**Foco orientativo del reto:** CCRTS/OSEP: alcance, arquitectura DMZ, hallazgo y retest; cobertura parcial y solo loopback.  

**Tiempo estimado:** 120 min (estimación, aún no medida con cohortes).  
**Prerrequisitos:** Conocer HTTP, redes Docker internas y límites de la topología DMZ local.  
**Objetivo:** Evaluar un servicio local con gateway publicado solo en loopback y API privada.

## Preparación

Lee `../../src/REGLAS.md`. El perfil Compose exclusivo es `red-25`. Desde la raíz ejecuta `src\scripts\iniciar-laboratorio.ps1 -Equipo red -Numero 25`. El lanzador detiene otros servicios de este proyecto antes de iniciar este reto. Gateway de práctica de la DMZ: `http://127.0.0.1:8084`; la API backend no publica puertos. Detén el reto con `src\scripts\detener-laboratorio.ps1`. Artefacto: `../../src/laboratorio/dmz-range/README.md`.

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. Inicia red-25; dibuja DMZ y zona de aplicación desde Compose y ejecuta `python src\laboratorio\dmz-range\verify_matrix.py --mode practice`. No uses escáneres ni cambies el destino fijo.
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
