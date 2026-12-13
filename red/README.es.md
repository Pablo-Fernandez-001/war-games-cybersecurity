# Ruta Red Team autorizado

**English:** [English version](README.md)

Hay 30 laboratorios numerados. El número no implica que la dificultad suba estrictamente de uno al siguiente. Cada reto tiene su guía y la solución con spoilers en `surrender/SOLUCION.es.md`.
`D1–D4` estima complejidad; `T0–T3` estima profundidad demostrada. No son equivalencias oficiales NICE, SFIA, CREST u OSCP. Los primeros 20 son mayormente análisis guiado/documental (`D1/D2`, `T0/T1`). Los laboratorios 21–24 añaden una tarea guiada integrada (`D1/T3`), análisis ambiguo sin operación (`D4/T1`), práctica verificable (`D3/T2`) y un capstone multi-componente (`D4/T3`). Las clasificaciones 21–24 son provisionales hasta probar el runtime y pilotear la rúbrica. Los 25–29 añaden DMZ multi-zona, Kubernetes, identidad cloud y AI; sus ratings también son provisionales y no equivalen a certificaciones.

Para escoger un reto ejecutable con Docker, usa desde la raíz:

```powershell
.\src\scripts\iniciar-laboratorio.ps1 -Equipo red -Numero 00
.\src\scripts\detener-laboratorio.ps1
```

Reemplaza `00` por el número deseado. Los retos indicados como Offline no inician contenedores.

| # | Laboratorio | Dificultad | Profundidad | Minutos | Ejecución |
|---:|---|---|---|---:|---|
| 00 | [Patito: alcance y observación](00-patito/GUIA.es.md) | D1 | T0 | 15 min | Docker (`red-00`) |
| 01 | [HTTP sin adivinar](01-principiante/GUIA.es.md) | D1 | T0 | 15 min | Docker (`red-01`) |
| 02 | [Configuración de demostración](02-intermedio/GUIA.es.md) | D1 | T0 | 20 min | Docker (`red-02`) |
| 03 | [Lectura de flujos offline](03-avanzado/GUIA.es.md) | D2 | T1 | 20 min | Offline |
| 04 | [Hijacked Day: informe](04-hijacked-day/GUIA.es.md) | D2 | T1 | 30 min | Offline |
| 05 | [Inventario de cabeceras](05-cabeceras-http/GUIA.es.md) | D1 | T0 | 20 min | Docker (`red-05`) |
| 06 | [Modelado de amenazas](06-modelado-amenazas/GUIA.es.md) | D2 | T1 | 25 min | Offline |
| 07 | [Revisión de identidad](07-identidad-segura/GUIA.es.md) | D2 | T1 | 30 min | Offline |
| 08 | [Revisión de validación](08-validacion-entradas/GUIA.es.md) | D2 | T1 | 20 min | Offline |
| 09 | [API: contrato documentado](09-api-contratos/GUIA.es.md) | D2 | T1 | 25 min | Offline |
| 10 | [Segmentación: diseño](10-redes-segmentadas/GUIA.es.md) | D2 | T1 | 30 min | Offline |
| 11 | [DNS: análisis de registros](11-dns-forense/GUIA.es.md) | D2 | T1 | 20 min | Offline |
| 12 | [BLE: lectura offline](12-ble-sintetico/GUIA.es.md) | D2 | T1 | 20 min | Offline |
| 13 | [Codificación no es cifrado](13-codificacion/GUIA.es.md) | D1 | T0 | 15 min | Offline |
| 14 | [Assembly estático](14-assembly-estatico/GUIA.es.md) | D1 | T0 | 30 min | Offline |
| 15 | [Cloud IAM tabletop](15-cloud-iam-tabletop/GUIA.es.md) | D2 | T1 | 30 min | Offline |
| 16 | [Configuración de contenedores](16-config-contenedores/GUIA.es.md) | D2 | T1 | 30 min | Offline |
| 17 | [Manejo de secretos](17-secretos-sinteticos/GUIA.es.md) | D1 | T0 | 25 min | Offline |
| 18 | [Informe profesional](18-informe-profesional/GUIA.es.md) | D2 | T1 | 30 min | Offline |
| 19 | [Capstone Red: evaluación segura](19-capstone-red/GUIA.es.md) | D2 | T1 | 60 min | Offline |
| 20 | [Matriz de autorización de API local](20-api-autorizacion/GUIA.es.md) | D2 | T2 | 90 min | Docker (`red-20`) |
| 21 | [Handoff guiado de un hallazgo](21-handoff-guiado/GUIA.es.md) | D1 | T3 | 45 min | Docker (`red-21`) |
| 22 | [Paquete de evidencia contradictoria](22-evidencia-ambigua/GUIA.es.md) | D4 | T1 | 120 min | Offline |
| 23 | [Verificación multipunto local](23-verificacion-multipunto/GUIA.es.md) | D3 | T2 | 90 min | Docker (`red-23`) |
| 24 | [Assessment integrado con handoff](24-assessment-integrado/GUIA.es.md) | D4 | T3 | 240 min | Docker (`red-24`) |
| 25 | [Assessment de DMZ multi-zona](25-dmz-multizona/GUIA.es.md) | D4 | T2 | 120 min | Docker (`red-25`) |
| 26 | [CTF original: análisis estático benigno](26-reverse-estatico/GUIA.es.md) | D3 | T1 | 75 min | Offline |
| 27 | [Revisión de postura Kubernetes](27-kubernetes-postura/GUIA.es.md) | D4 | T1 | 90 min | Offline |
| 28 | [Assessment de identidad cloud](28-cloud-identidad/GUIA.es.md) | D3 | T1 | 90 min | Offline |
| 29 | [Capstone Red: DMZ, evidencia y retest](29-capstone-dmz/GUIA.es.md) | D4 | T3 | 240 min | Docker (`red-29`) |
