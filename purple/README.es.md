# Ruta Purple Team de validación

**English:** [English version](README.md)

Hay 30 laboratorios numerados. El número no implica que la dificultad suba estrictamente de uno al siguiente. Cada reto tiene su guía y la solución con spoilers en `surrender/SOLUCION.es.md`.
`D1–D4` estima complejidad; `T0–T3` estima profundidad demostrada. No son equivalencias oficiales NICE, SFIA, CREST u OSCP. Los primeros 20 son mayormente análisis guiado/documental (`D1/D2`, `T0/T1`). Los laboratorios 21–24 añaden una tarea guiada integrada (`D1/T3`), análisis ambiguo sin operación (`D4/T1`), práctica verificable (`D3/T2`) y un capstone multi-componente (`D4/T3`). Las clasificaciones 21–24 son provisionales hasta probar el runtime y pilotear la rúbrica. Los 25–29 añaden DMZ multi-zona, Kubernetes, identidad cloud y AI; sus ratings también son provisionales y no equivalen a certificaciones.

Para escoger un reto ejecutable con Docker, usa desde la raíz:

```powershell
.\src\scripts\iniciar-laboratorio.ps1 -Equipo purple -Numero 00
.\src\scripts\detener-laboratorio.ps1
```

Reemplaza `00` por el número deseado. Los retos indicados como Offline no inician contenedores.

| # | Laboratorio | Dificultad | Profundidad | Minutos | Ejecución |
|---:|---|---|---|---:|---|
| 00 | [Patito: Red ↔ Blue](00-patito/GUIA.es.md) | D2 | T1 | 25 min | Docker (`purple-00`) |
| 01 | [Prueba de aceptación web](01-principiante/GUIA.es.md) | D2 | T1 | 30 min | Docker (`purple-01`) |
| 02 | [Validación de hardening](02-intermedio/GUIA.es.md) | D2 | T1 | 35 min | Docker (`purple-02`) |
| 03 | [Correlación de eventos](03-avanzado/GUIA.es.md) | D2 | T1 | 35 min | Docker (`purple-03`) |
| 04 | [Hijacked Day: coordinación](04-hijacked-day/GUIA.es.md) | D2 | T1 | 60 min | Offline |
| 05 | [Validación de flujos](05-flujos-y-alertas/GUIA.es.md) | D2 | T1 | 30 min | Offline |
| 06 | [BLE y privacidad](06-ble-privacidad/GUIA.es.md) | D2 | T1 | 20 min | Offline |
| 07 | [Decodificación controlada](07-codificacion-segura/GUIA.es.md) | D1 | T0 | 15 min | Offline |
| 08 | [Revisión assembly](08-analisis-estatico/GUIA.es.md) | D1 | T0 | 30 min | Offline |
| 09 | [Datos mínimos](09-datos-minimos/GUIA.es.md) | D2 | T1 | 25 min | Offline |
| 10 | [Revisión de segmentación](10-segmentacion/GUIA.es.md) | D2 | T1 | 30 min | Offline |
| 11 | [Identidad y alertas](11-identidad-y-alertas/GUIA.es.md) | D2 | T1 | 30 min | Offline |
| 12 | [Recuperación verificable](12-copias-y-recuperacion/GUIA.es.md) | D2 | T1 | 40 min | Offline |
| 13 | [Controles Cloud](13-cloud-controles/GUIA.es.md) | D2 | T1 | 35 min | Offline |
| 14 | [Política web](14-politica-web/GUIA.es.md) | D1 | T0 | 25 min | Docker (`purple-14`) |
| 15 | [Cobertura de telemetría](15-telemetria/GUIA.es.md) | D2 | T1 | 35 min | Offline |
| 16 | [Priorización de hallazgos](16-priorizacion/GUIA.es.md) | D2 | T1 | 35 min | Offline |
| 17 | [Respuesta coordinada](17-respuesta-coordinada/GUIA.es.md) | D2 | T1 | 50 min | Offline |
| 18 | [Pruebas de regresión](18-regresion/GUIA.es.md) | D2 | T1 | 30 min | Offline |
| 19 | [Capstone Purple: día de incidente](19-capstone-purple/GUIA.es.md) | D2 | T1 | 60 min | Offline |
| 20 | [Ciclo API: prueba, evento y corrección](20-ciclo-api-registro/GUIA.es.md) | D3 | T2 | 120 min | Docker (`purple-20`) |
| 21 | [Ciclo guiado Red→Blue→Purple](21-ciclo-guiado/GUIA.es.md) | D1 | T3 | 60 min | Docker (`purple-21`) |
| 22 | [Revisión Purple de evidencia ambigua](22-revision-ambigua/GUIA.es.md) | D4 | T1 | 120 min | Offline |
| 23 | [Regresión multipunto](23-regresion-multipunto/GUIA.es.md) | D3 | T2 | 90 min | Docker (`purple-23`) |
| 24 | [Capstone D4/T3: evaluación y retest](24-capstone-integrado/GUIA.es.md) | D4 | T3 | 240 min | Docker (`purple-24`) |
| 25 | [Purple: validación independiente de DMZ](25-purple-dmz/GUIA.es.md) | D4 | T3 | 180 min | Docker (`purple-25`) |
| 26 | [Fix-the-Flag original: hardening Kubernetes](26-fix-the-flag-kubernetes/GUIA.es.md) | D3 | T1 | 90 min | Offline |
| 27 | [Purple: ciclo de identidad cloud](27-ciclo-identidad-cloud/GUIA.es.md) | D4 | T1 | 90 min | Offline |
| 28 | [Validación Purple de controles AI](28-validacion-ai/GUIA.es.md) | D3 | T1 | 75 min | Offline |
| 29 | [Capstone Purple: rango multi-zona](29-capstone-rango-integrado/GUIA.es.md) | D4 | T3 | 240 min | Docker (`purple-29`) |
