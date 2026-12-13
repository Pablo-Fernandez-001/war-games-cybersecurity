# War Games Cybersecurity

Laboratorio educativo y autocontenido para practicar ciberseguridad desde tres perspectivas profesionales: **Red Team, Blue Team y Purple Team**. Los ejercicios son originales, progresivos y están pensados para ejecutarse localmente con Docker o analizarse sin contenedores. El objetivo es aprender metodología, controles, análisis de evidencia y comunicación profesional, no probar sistemas de terceros.

> **Alcance:** solo objetivos de práctica incluidos en este repositorio, datos sintéticos y puertos publicados en `127.0.0.1`. No uses las técnicas o herramientas de este laboratorio contra servicios, redes, cuentas o dispositivos ajenos.

## Qué incluye

- **90 laboratorios:** 30 por equipo, numerados `00–29`, desde ejercicios guiados hasta capstones multi-componente.
- **Guía y solución para cada reto:** `GUIA.md`, `lab.json` con nivel y requisitos, y `surrender/SOLUCION.md` con spoilers.
- **Selector de un solo laboratorio:** cada reto tiene perfil Compose propio; el lanzador muestra dificultad, profundidad y foco de certificación antes de iniciarlo.
- **Ejercicios Docker y offline:** no hace falta levantar Docker para los análisis documentales y de artefactos sintéticos.
- **Rango multi-zona:** el nuevo escenario DMZ separa gateway y API en redes Docker internas; las APIs no publican puertos y los gateways solo escuchan en loopback.
- **Rutas profesionales orientativas:** cada laboratorio se relaciona con objetivos de certificaciones legítimas, sin afirmar equivalencia ni garantía de aprobación.
- **Datos sintéticos:** eventos, identidades, registros, políticas y evidencias de práctica son ficticios.

## Rutas por equipo

| Equipo | Enfoque | Ejemplos de ejercicios avanzados |
|---|---|---|
| `red/` | Alcance autorizado, revisión de controles, evaluación local, evidencias e informes. | Matriz fija de autorización, DMZ multi-zona, análisis estático benigno y assessment con handoff. |
| `blue/` | Triage, correlación de eventos, detección, respuesta y análisis forense sintético. | Correlación de logs gateway/API, auditoría Kubernetes, cambios de identidad cloud y triage de servicio AI. |
| `purple/` | Validar que una prueba sea observable, que el control corrija el hallazgo y que el retest cierre el ciclo. | Retest de la DMZ, hardening basado en evidencias, validación de identidad y capstone multi-zona. |

Cada equipo tiene un índice en `red/README.md`, `blue/README.md` y `purple/README.md`. Para elegir un reto, revisa su nivel y requisitos antes de iniciarlo:

```text
red/25-dmz-multizona/GUIA.md
red/25-dmz-multizona/lab.json
red/25-dmz-multizona/surrender/SOLUCION.md  # contiene spoilers
```

### Dificultad y profundidad

Los niveles **D1–D4** describen la complejidad del reto; **T0–T3**, la profundidad de trabajo que el ejercicio permite demostrar. Son escalas locales, no niveles oficiales ni conversiones a NICE, SFIA, CREST, OffSec o GIAC. Los niveles nuevos son provisionales hasta validar el runtime de Docker y pilotearlos con estudiantes. Consulta [`src/ESCALA.md`](src/ESCALA.md) para la rúbrica completa.

## Requisitos

- Windows con PowerShell (las instrucciones siguientes usan rutas y scripts de PowerShell).
- Docker Desktop con el motor de contenedores **Linux** y Docker Compose v2, solo para los laboratorios con contenedor.
- Python 3, solo para ejecutar las pruebas locales, verificadores y el generador del catálogo.

No hay dependencias Python externas para los servicios nuevos del rango DMZ. La primera compilación puede descargar la imagen base oficial `python:3.12-slim`.

## Inicio rápido

Clona el repositorio y entra en su directorio:

```powershell
git clone https://github.com/Pablo-Fernandez-001/war-games-cybersecurity.git
Set-Location .\war-games-cybersecurity
```

Inicia **un solo reto** por vez, indicando el equipo y un número de `00` a `29`:

```powershell
.\src\scripts\iniciar-laboratorio.ps1 -Equipo red -Numero 25
.\src\scripts\iniciar-laboratorio.ps1 -Equipo blue -Numero 25
.\src\scripts\iniciar-laboratorio.ps1 -Equipo purple -Numero 25
```

El lanzador presenta el nivel D/T y la ruta de certificación del reto, detiene los servicios anteriores de este proyecto y activa su perfil exclusivo. Los laboratorios offline/tabletop muestran sus instrucciones y no levantan contenedores. Para cerrar el reto:

```powershell
.\src\scripts\detener-laboratorio.ps1
```

No levantes todos los perfiles a la vez. En particular, `red/25` usa solo el par de práctica; los perfiles Blue/Purple 25 y los capstones 29 comparan práctica y referencia. Cada contenedor del rango DMZ tiene límites de 96 MiB de memoria y 0.25 CPU.

### Ejemplo: rango DMZ

El reto Red 25 inicia la práctica en `http://127.0.0.1:8084`. Ejecuta solo la matriz fija incluida en el proyecto:

```powershell
python .\src\laboratorio\dmz-range\verify_matrix.py --mode practice
```

Blue/Purple 25 y los capstones 29 incluyen la referencia endurecida en `http://127.0.0.1:8085`:

```powershell
python .\src\laboratorio\dmz-range\verify_matrix.py --mode full
docker compose logs dmz-gateway-practice dmz-api-practice dmz-gateway-reference dmz-api-reference
```

El verificador no acepta hosts ni puertos como argumentos; solo consulta los destinos loopback fijos. En la práctica, la identidad cruzada accede a un registro ficticio; la referencia devuelve `403`. Las APIs no tienen puertos publicados. La topología, los límites y los criterios de cierre están en [`src/laboratorio/dmz-range/README.md`](src/laboratorio/dmz-range/README.md).

## Estructura del repositorio

```text
red/                         30 laboratorios Red Team
blue/                        30 laboratorios Blue Team
purple/                      30 laboratorios Purple Team
src/
  scripts/                   lanzador y generador del catálogo
  laboratorio/
    web-demo/                aplicación didáctica y referencia web
    api-lab/                 caso de autorización sintético
    dmz-range/               gateways de loopback y APIs privadas
    cert-prep/               casos y evidencias sintéticas multi-fuente
    blue/                    eventos de práctica y analizador defensivo
    sintetico/               muestras offline de red, BLE, assembly y más
  CERTIFICACIONES.md         rutas objetivo, fuentes y límites de cobertura
  ESCALA.md                  rúbrica local D/T
  REGLAS.md                  alcance y controles de seguridad
compose.yaml                 servicios, redes internas y perfiles por reto
README.md                    esta guía
```

Los servicios de red se publican únicamente en `127.0.0.1:8080–8085`. Las redes Docker `dmz` y `application` son internas; las APIs del rango DMZ solo son alcanzables desde su gateway. Los contenedores no usan modo privilegiado, socket Docker ni montajes personales del host. El aislamiento de Docker reduce exposición, pero no sustituye una VM dedicada cuando se experimenta con software de riesgo.

## Certificaciones y eventos

Las rutas sugeridas incluyen **CREST CCRTS** y **OffSec OSEP/PEN-300** para Red; **GIAC GSE**, GCFA y GCIA para objetivos Blue/DFIR; y **MITRE ATT&CK Defender Purple Teaming Methodology** para Purple. Black Hat ofrece certificado de finalización para sus Trainings y exámenes adicionales solo en algunos cursos; no hay una certificación universal llamada “Black Hat”. Las prácticas 25–29 se inspiran en formatos públicos de CTF, talleres y hardening, pero son originales: no reproducen exámenes, flags ni materiales de cursos.

Estas rutas son referencias de aprendizaje, no equivalencias oficiales ni promesas de aprobación. Revisa [`src/CERTIFICACIONES.md`](src/CERTIFICACIONES.md) para las fuentes de los emisores y las brechas de cobertura.

## Seguridad y límites

- Practica solo en los servicios locales y artefactos incluidos en este repositorio; nunca apuntes herramientas a otro host, dominio, red, cuenta o dispositivo.
- No se incluyen ransomware ejecutable, spyware, robo o exfiltración de credenciales/datos, persistencia, evasión ni automatización de movimiento lateral.
- BLE, DNS, redes, identidad cloud, Kubernetes, AI, reverse engineering y respuesta a incidentes se cubren con datos sintéticos, análisis estático o ejercicios tabletop.
- Detén el laboratorio si aparece tráfico fuera del objetivo, datos reales o un servicio que no reconoces.

Lee [`src/REGLAS.md`](src/REGLAS.md) antes de practicar. El aislamiento de contenedores no convierte una prueba externa en autorizada.

## Desarrollo y comprobaciones

Desde la raíz del proyecto:

```powershell
python .\src\scripts\generate_labs.py --refresh
docker compose config --quiet
python -m unittest discover -s .\src\laboratorio\dmz-range\tests -v
python .\src\laboratorio\web-demo\test_app.py
python -m unittest discover -s .\src\laboratorio\api-lab\tests -v
```

Los starters de algunos laboratorios son deliberadamente incompletos: las pruebas de aceptación de esos retos pasan cuando el estudiante los resuelve. Consulta [`src/CONTRIBUTING.md`](src/CONTRIBUTING.md) para las pautas de aportes.

**Licencia:** este repositorio todavía no incluye un archivo `LICENSE`. Hasta que se elija y añada una licencia, su publicación en GitHub no concede permisos adicionales de reutilización.
