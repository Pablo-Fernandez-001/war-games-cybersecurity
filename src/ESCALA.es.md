# Escala de dificultad y profundidad

**English:** [English version](ESCALA.md)

## Importante: no existe una conversión universal

Las letras `D` y `T` de este proyecto son una **rúbrica local para comparar ejercicios**, no niveles oficiales de una certificación ni una acreditación de competencia laboral.

- **NIST NICE** organiza trabajo en tareas, conocimientos, habilidades, competencias y roles. Sirve para mapear resultados observables; no asigna automáticamente “principiante/intermedio/avanzado” a un laboratorio.
- **SFIA 9** describe autonomía, complejidad, influencia y responsabilidad. Su habilidad de Penetration Testing define niveles de responsabilidad profesionales; completar un ejercicio de minutos no permite conceder a una persona un nivel SFIA.
- **CREST CRT** y **OffSec OSCP+** comprueban destrezas prácticas mediante evaluaciones propias. Sus resultados y alcances no se pueden inferir de una lectura de logs ni convertir en una escala genérica para este catálogo.

## Dificultad del reto (`D`)

- **D1 — Guiado:** una operación o decisión conocida, con pasos y criterio explícitos.
- **D2 — Aplicado:** evidencia acotada y pocas alternativas; requiere justificar una decisión.
- **D3 — Práctico:** varios pasos independientes, troubleshooting y comprobación reproducible en un componente.
- **D4 — Avanzado:** varios componentes, evidencia ambigua, restricciones y decisiones con impacto. Puede ser solo análisis (`T1`) o incluir operación y retest (`T3`); la dificultad no implica que el desempeño completo se haya demostrado.

## Profundidad profesional demostrada (`T`)

- **T0 — Exposición:** lectura, reconocimiento o demostración guiada; no acredita desempeño.
- **T1 — Muestra analítica:** produce una conclusión o artefacto acotado; la operación completa no se valida.
- **T2 — Práctica local:** ejecuta una tarea real en el laboratorio y verifica resultados positivos/negativos.
- **T3 — Integrado:** completa un flujo verificable entre sistemas/roles, con evidencia trazable, handoff, remediación y retest independiente. Una guía detallada puede hacer sencilla la tarea (`D1`) sin reducir la profundidad del flujo que se documenta.

`D` y `T` son ejes distintos. Una tarea puede ser conceptualmente difícil pero no demostrar operación práctica, o sencilla pero efectivamente ejecutada.

## Calibración del catálogo actual

Los primeros 60 ejercicios (`00–19`) se basan en guías cortas, datasets pequeños y escenarios ficticios. La revisión de dos agentes independientes coincide en que casi todos son `D1` o `D2`, `T0` o `T1`; no deben venderse como certificación, job-ready, OSCP-equivalente ni práctica avanzada.

Los laboratorios `20` añaden matrices API y parser ejecutables. Los `21–24` amplían la combinación de ejes con flujo guiado integrado (`D1/T3`), análisis de evidencia ambigua sin operación (`D4/T1`), práctica local verificable (`D3/T2`) y capstones multi-componente (`D4/T3`). Los `25–29` agregan assessment de DMZ multi-zona, análisis de Kubernetes/IAM/AI y capstones Red/Blue/Purple (`D4/T2`, `D4/T1`, `D3/T1` y `D4/T3` según el ejercicio). Estos niveles son **provisionales hasta validar los perfiles Docker y pilotear la rúbrica con estudiantes**. No equivalen a certificaciones ni prueban por sí solos preparación laboral.

La tarea compleja no tiene que ser una operación ofensiva: las prácticas D4/T1 se resuelven con paquetes sintéticos offline; las D4/T2 y D4/T3 del rango DMZ usan solo servicios locales fijos, redes Docker internas, evidencia sintética, mitigación y retest.

## Referencias internacionales

- [NIST NICE Framework — Getting Started](https://www.nist.gov/itl/applied-cybersecurity/nice/nice-framework-resource-center/getting-started)
- [SFIA 9 — Penetration testing (PENT)](https://sfia-online.org/es/sfia-9/skills/penetration-testing)
- [CREST — Registered Penetration Tester](https://www.crest-approved.org/skills-certifications-careers/crest-registered-penetration-tester/)
- [OffSec — OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [HTB Academy — training paths](https://www.hackthebox.com/individuals/academy)
