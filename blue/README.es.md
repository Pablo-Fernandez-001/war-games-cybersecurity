# Ruta Blue Team defensivo

**English:** [English version](README.md)

Hay 30 laboratorios numerados. El número no implica que la dificultad suba estrictamente de uno al siguiente. Cada reto tiene su guía y la solución con spoilers en `surrender/SOLUCION.es.md`.
`D1–D4` estima complejidad; `T0–T3` estima profundidad demostrada. No son equivalencias oficiales NICE, SFIA, CREST u OSCP. Los primeros 20 son mayormente análisis guiado/documental (`D1/D2`, `T0/T1`). Los laboratorios 21–24 añaden una tarea guiada integrada (`D1/T3`), análisis ambiguo sin operación (`D4/T1`), práctica verificable (`D3/T2`) y un capstone multi-componente (`D4/T3`). Las clasificaciones 21–24 son provisionales hasta probar el runtime y pilotear la rúbrica. Los 25–29 añaden DMZ multi-zona, Kubernetes, identidad cloud y AI; sus ratings también son provisionales y no equivalen a certificaciones.

Para escoger un reto ejecutable con Docker, usa desde la raíz:

```powershell
.\src\scripts\iniciar-laboratorio.ps1 -Equipo blue -Numero 00
.\src\scripts\detener-laboratorio.ps1
```

Reemplaza `00` por el número deseado. Los retos indicados como Offline no inician contenedores.

| # | Laboratorio | Dificultad | Profundidad | Minutos | Ejecución |
|---:|---|---|---|---:|---|
| 00 | [Patito: triage de eventos](00-patito/GUIA.es.md) | D1 | T0 | 15 min | Docker (`blue-00`) |
| 01 | [Línea base web](01-principiante/GUIA.es.md) | D1 | T0 | 20 min | Docker (`blue-01`) |
| 02 | [Cabeceras y hardening](02-intermedio/GUIA.es.md) | D1 | T0 | 20 min | Docker (`blue-02`) |
| 03 | [Calidad de eventos](03-avanzado/GUIA.es.md) | D2 | T1 | 25 min | Docker (`blue-03`) |
| 04 | [Hijacked Day: triage](04-hijacked-day/GUIA.es.md) | D2 | T1 | 40 min | Offline |
| 05 | [Flujos de red offline](05-flujos-red/GUIA.es.md) | D2 | T1 | 20 min | Offline |
| 06 | [BLE: telemetría](06-ble-offline/GUIA.es.md) | D2 | T1 | 20 min | Offline |
| 07 | [Lógica de detección](07-reglas-deteccion/GUIA.es.md) | D2 | T1 | 30 min | Offline |
| 08 | [Investigación inicial](08-investigacion-incidente/GUIA.es.md) | D2 | T1 | 40 min | Offline |
| 09 | [Minimización de datos](09-proteccion-datos/GUIA.es.md) | D2 | T1 | 25 min | Offline |
| 10 | [Hardening de Docker](10-hardening-docker/GUIA.es.md) | D2 | T1 | 30 min | Offline |
| 11 | [Logs de identidad](11-identidad-logs/GUIA.es.md) | D2 | T1 | 20 min | Offline |
| 12 | [Gestión de vulnerabilidades](12-gestion-vulnerabilidades/GUIA.es.md) | D2 | T1 | 35 min | Offline |
| 13 | [Amenazas y controles](13-modelado-amenazas/GUIA.es.md) | D2 | T1 | 30 min | Offline |
| 14 | [Ransomware tabletop](14-ransomware-tabletop/GUIA.es.md) | D2 | T1 | 45 min | Offline |
| 15 | [Cloud IAM review](15-cloud-iam-review/GUIA.es.md) | D2 | T1 | 30 min | Offline |
| 16 | [Revisión estática de código](16-revision-codigo/GUIA.es.md) | D1 | T0 | 20 min | Offline |
| 17 | [Ajuste de alertas](17-ajuste-alertas/GUIA.es.md) | D2 | T1 | 30 min | Offline |
| 18 | [Validación Purple](18-validacion-purple/GUIA.es.md) | D2 | T1 | 40 min | Offline |
| 19 | [Capstone Blue: respuesta](19-capstone-blue/GUIA.es.md) | D2 | T1 | 60 min | Offline |
| 20 | [Parser de telemetría ruidosa](20-parser-eventos/GUIA.es.md) | D3 | T2 | 150 min | Offline |
| 21 | [Cierre guiado de incidente](21-cierre-guiado/GUIA.es.md) | D1 | T3 | 45 min | Offline |
| 22 | [Triage de evidencia ambigua](22-triage-evidencia-ambigua/GUIA.es.md) | D4 | T1 | 120 min | Offline |
| 23 | [Correlación multifuente](23-correlacion-multifuente/GUIA.es.md) | D3 | T2 | 180 min | Offline |
| 24 | [Respuesta integrada y retest](24-respuesta-integrada/GUIA.es.md) | D4 | T3 | 240 min | Offline |
| 25 | [Detección en DMZ segmentada](25-deteccion-dmz/GUIA.es.md) | D4 | T2 | 120 min | Docker (`blue-25`) |
| 26 | [Hunt de auditoría Kubernetes](26-hunt-kubernetes/GUIA.es.md) | D4 | T1 | 90 min | Offline |
| 27 | [Hunt de identidad cloud](27-hunt-identidad-cloud/GUIA.es.md) | D4 | T1 | 90 min | Offline |
| 28 | [Triage de servicio AI](28-triage-ai/GUIA.es.md) | D3 | T1 | 75 min | Offline |
| 29 | [Capstone Blue: incidente en DMZ](29-capstone-soc-dmz/GUIA.es.md) | D4 | T3 | 240 min | Docker (`blue-29`) |
