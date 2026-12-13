# War Games Cybersecurity

**English:** [English version](README.md)

Laboratorio educativo y autocontenido para practicar ciberseguridad desde tres perspectivas profesionales: **Red Team, Blue Team y Purple Team**. Incluye objetivos locales en Docker, evidencias sintéticas, análisis offline y capstones guiados. Enseña evaluación autorizada, controles defensivos, análisis de incidentes y comunicación profesional; no está diseñado para atacar sistemas ajenos.

> **Alcance:** usa únicamente los objetivos y artefactos sintéticos incluidos. Los servicios se limitan a `127.0.0.1`; nunca apuntes herramientas o técnicas de este laboratorio a hosts, redes, cuentas o dispositivos de terceros.

## Contenido

- **90 laboratorios originales:** 30 por equipo, numerados `00–29`, desde fundamentos guiados hasta capstones multi-componente.
- **Guía, metadatos y solución con spoilers por reto:** `GUIA.md`, `lab.json` y `surrender/SOLUCION.es.md`. Se conservan los nombres históricos de archivos para no romper rutas; el contenido principal está en inglés.
- **Lanzador de un solo laboratorio:** muestra dificultad, profundidad demostrada, prerrequisitos y foco de certificación antes de iniciar el perfil Compose.
- **Ejercicios Docker y offline:** los análisis y tabletop no requieren contenedores.
- **Rango DMZ multi-zona:** gateways solo en loopback, APIs privadas, redes Docker internas y un fallo sintético de autorización con referencia endurecida.
- **Datos ficticios:** identidades, registros, políticas y eventos no provienen de incidentes reales.

## Equipos y rutas

| Equipo | Enfoque | Ejemplos avanzados |
|---|---|---|
| `red/` | Alcance autorizado, pruebas locales, evidencia e informes. | Matriz de autorización, DMZ segmentada, análisis estático benigno y handoff. |
| `blue/` | Triage, correlación, detección y respuesta defensiva. | Logs de gateway/API, auditoría Kubernetes, cambios de identidad cloud y eventos AI. |
| `purple/` | Validar que las pruebas generen señales, las correcciones funcionen y el retest cierre el ciclo. | Retest DMZ, hardening, validación de identidad y capstones integrados. |

Consulta los índices en español `red/README.es.md`, `blue/README.es.md` y `purple/README.es.md`. Antes de elegir un reto, revisa su `GUIA.es.md` y `lab.json`. Las escalas `D1–D4` y `T0–T3` son locales, no equivalencias oficiales. Consulta `src/ESCALA.es.md`.

## Inicio rápido

Requisitos: Windows con PowerShell; Docker Desktop con motor Linux y Compose v2 para los retos con contenedor; Python 3 para pruebas y generación del catálogo.

```powershell
git clone https://github.com/Pablo-Fernandez-001/war-games-cybersecurity.git
Set-Location .\war-games-cybersecurity
.\src\scripts\iniciar-laboratorio.ps1 -Team red -Number 25
.\src\scripts\detener-laboratorio.ps1
```

Elige **un solo reto a la vez**, con un equipo y número entre `00` y `29`. El lanzador muestra sus niveles D/T y su foco de certificación antes de activarlo. Los ejercicios offline/tabletop no levantan contenedores.

### Rango DMZ

Red 25 publica el gateway de práctica únicamente en `http://127.0.0.1:8084`. Ejecuta solo el verificador fijo incluido:

```powershell
python .\src\laboratorio\dmz-range\verify_matrix.py --mode practice
```

Blue/Purple 25 y los capstones 29 comparan práctica con referencia endurecida en `http://127.0.0.1:8085`, usando redes Docker internas. El verificador no acepta host ni puerto configurables; las APIs no tienen puertos publicados.

## Organización

- `red/`, `blue/`, `purple/`: 30 laboratorios por equipo; cada reto tiene guía, metadatos y una solución con spoilers.
- `compose.yaml`: servicios, redes internas y perfiles por laboratorio.
- `src/scripts/`: lanzador individual y generador del catálogo.
- `src/laboratorio/`: aplicaciones didácticas, APIs, rango DMZ y muestras sintéticas.
- `src/CERTIFICACIONES.es.md`: rutas profesionales, fuentes y límites.
- `src/REGLAS.es.md`: alcance autorizado y seguridad.

Las referencias de certificación (CREST CCRTS, OffSec OSEP/PEN-300, GIAC GSE y MITRE ATT&CK Defender) orientan el aprendizaje; no prometen equivalencia ni aprobación. Black Hat ofrece certificados de finalización y exámenes adicionales solo en algunos cursos, no una certificación universal. El repositorio todavía no incluye licencia; su publicación no concede permisos adicionales de reutilización.

Lee `src/REGLAS.es.md` antes de practicar. No se incluyen ransomware ejecutable, spyware, robo/exfiltración, persistencia, evasión ni movimiento lateral automatizado. Los ejercicios de red, BLE, cloud, Kubernetes, AI y reverse engineering usan datos sintéticos, análisis estático o tabletop.

Para leer la guía principal en inglés, vuelve a [`README.md`](README.md). Las versiones en español están disponibles como [`src/CERTIFICACIONES.es.md`](src/CERTIFICACIONES.es.md), [`src/ESCALA.es.md`](src/ESCALA.es.md), [`src/REGLAS.es.md`](src/REGLAS.es.md) y `README.es.md` dentro de cada equipo y laboratorio.
