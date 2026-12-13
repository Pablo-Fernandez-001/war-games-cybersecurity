# Objetivos de certificación por equipo

**English:** [English version](CERTIFICACIONES.md)

## Límites

No existe una clasificación universal para comparar la dificultad de certificaciones de disciplinas distintas. “Black hat” describe actividad no autorizada, no una credencial profesional que conceda permiso. El laboratorio se orienta a roles legítimos, con alcance escrito y objetivos controlados.

La selección siguiente usa el nivel y alcance que declaran los emisores; no promete que esta colección baste para aprobar. Los campos `certification_track` de cada `lab.json` y las guías vinculan cada ejercicio con su ruta orientativa, no con preguntas, máquinas ni material de examen propietario.

## Credenciales objetivo

| Equipo | Objetivo avanzado | Complemento o base | Razón y límite |
|---|---|---|---|
| Red | **CREST CCRTS** (Certified Red Team Specialist) y **OffSec OSEP/PEN-300** | OSCP+/PEN-200 como base técnica; RTO II como especialización alternativa; Black Hat Training de tema pertinente | CREST clasifica CCRTS como avanzado y OSEP es formación avanzada. Los cursos Black Hat solo ofrecen examen de certificación en algunas formaciones. Este laboratorio cubre fundamentos parciales y excluye objetivos operativos de mayor riesgo. |
| Blue | **GIAC GSE** como meta experta amplia | GCFA, GCIA y GCIH según especialidad; Black Hat Training de DFIR/defensa cuando esté disponible | GIAC presenta GSE como su nivel portfolio superior; actualmente pide seis certificaciones Practitioner y cuatro Applied Knowledge. Es una ruta amplia, no una certificación exclusivamente Blue. |
| Purple | **MITRE ATT&CK Defender — Purple Teaming Methodology Certification** | Competencias de una ruta Red avanzada y una ruta Blue/DFIR; ejercicios CTF originales y validación de controles | Es la credencial más directamente enfocada en método Purple de las consultadas; no afirmamos que sea la más difícil ni existe una escala común que permita compararla con GSE o CCRTS. |

Las guías de cada equipo ordenan sus 30 ejercicios como fundamentos, práctica y capstones. Los laboratorios 25–29 añaden una topología Docker multi-zona, Kubernetes, IAM/cloud, revisión de controles para servicios AI y un capstone entre equipos. Son ejercicios originales de práctica profesional, no reproducción de cursos, máquinas, flags ni exámenes.

## Black Hat y eventos de Las Vegas

“Black hat” no es una credencial profesional que autorice actividad no permitida. Black Hat USA entrega certificado de finalización a quienes asisten a sus Trainings; solo algunos cursos ofrecen un examen adicional para obtener una certificación temática **Black Hat Certified**. Por tanto, no existe una certificación Black Hat universal que sustituya a CCRTS, OSEP, GSE o MAD; hay que verificar curso, examen y convocatoria concretos.

La colección toma inspiración de formatos públicos de aprendizaje práctico: ejercicios CTF originales, análisis técnico, hardening “fix-the-flag”, nube, Kubernetes, triage y coordinación Purple. DEF CON presenta villages y concursos como espacios de talleres y CTF; Black Hat publica su propio catálogo de Trainings y exámenes opcionales. No copiamos flags, materiales de curso, exploits ni soluciones de terceros. Los retos permanecen sintéticos, limitados a loopback o tabletop y sin acceso a radios, nubes, sistemas o redes reales.

## Qué falta para preparación completa

La ruta Red de OffSec OSEP y CREST CCRTS incluye objetivos avanzados como técnicas de evasión, implantes, movimiento entre sistemas y operaciones C2. No replicamos esos procedimientos: ampliar esta colección hacia esos temas sería inseguro y tampoco es necesario para enseñar alcance, metodología, evidencia y reporte. Los ejercicios actuales son práctica complementaria, no sustituyen rangos licenciados por los emisores.

Para una preparación Blue/DFIR de nivel GSE faltan volumen y variedad de telemetría empresarial, sistemas Windows/Linux y flujos de investigación forense más amplios. Purple requiere campañas repetibles con mapeo ATT&CK, medición de cobertura y revisión independiente. Los D4/T3 actuales son prototipos locales; antes de presentarlos como nivel experto hay que probar los perfiles Docker y pilotear la rúbrica.

“Más difícil que la guerra” debe significar **más rigor**, no trampas arbitrarias: alcance explícito, evidencia incompleta pero analizable, criterios de parada, tiempos publicados, entregables reproducibles y calificación consistente. No se copiarán exámenes ni se subirá dificultad mediante acceso a objetivos externos.

## Fuentes de los emisores

- [CREST — Certified Red Team Specialist (CCRTS)](https://www.crest-approved.org/skills-certifications-careers/crest-certified-red-team-specialist/)
- [OffSec — PEN-300 / OSEP](https://www.offsec.com/courses/pen-300/)
- [OffSec — OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [GIAC — Portfolio Certifications / GSE](https://www.giac.org/get-certified/giac-portfolio-certifications)
- [GIAC — Cyber Defense certifications](https://www.giac.org/focus-areas/cyber-defense)
- [MITRE Engenuity — ATT&CK Defender](https://mad-certified.mitre-engenuity.org/)
- [Zero-Point Security — Red Team Ops II](https://www.zeropointsecurity.co.uk/course/red-team-ops-ii)
- [Black Hat USA 2026 — Trainings](https://www.blackhat.com/us-26/trainings.html)
- [Black Hat USA 2026 — Certifications and optional course exams](https://www.blackhat.com/us-26/certifications.html)
- [DEF CON 34 — Villages and hands-on events](https://defcon.org/html/defcon-34/dc-34-villages.html)
