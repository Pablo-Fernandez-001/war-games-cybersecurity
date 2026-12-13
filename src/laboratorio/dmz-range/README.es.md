# Rango multi-zona: DMZ, aplicación y operación

**English:** [English version](README.md)

Este rango reproduce una arquitectura pequeña con cuatro contenedores: dos gateways HTTP publicados únicamente en loopback y dos APIs privadas sin puertos del host. La DMZ y la zona de aplicación son redes Docker distintas, ambas `internal: true`; los gateways tienen acceso a ambas y cada API solo a la red de aplicación. El plano de operación usa `docker compose logs`, no una interfaz adicional en la red del laboratorio.

Para ahorrar recursos, `red/25` inicia solo el par de práctica (gateway y API); Blue/Purple 25 y los capstones 29 comparan las cuatro instancias. Cada contenedor tiene límites de 96 MiB y 0.25 CPU.

```text
Host 127.0.0.1:8084 ── Gateway de práctica ── API de práctica (privada)
Host 127.0.0.1:8085 ── Gateway endurecido ── API de referencia (privada)
                         DMZ                 Aplicación
```

La práctica contiene un único fallo intencional de autorización: una identidad sintética distinta al propietario puede leer un registro ficticio. La referencia devuelve `403` para identidad cruzada o anónima y conserva el acceso del propietario. No hay credenciales, datos reales, rutas arbitrarias, ejecución de comandos, explotación genérica ni salida a Internet.

Desde la raíz, el lanzador selecciona un perfil único:

```powershell
.\src\scripts\iniciar-laboratorio.ps1 -Equipo red -Numero 25
python .\src\laboratorio\dmz-range\verify_matrix.py --mode practice
```

Para comparar la práctica con la referencia, escoge `blue/25`, `purple/25` o el capstone `red|blue|purple/29` y ejecuta:

```powershell
python .\src\laboratorio\dmz-range\verify_matrix.py --mode full
docker compose logs dmz-gateway-practice dmz-api-practice dmz-gateway-reference dmz-api-reference
.\src\scripts\detener-laboratorio.ps1
```

El verificador no acepta host, puerto ni ruta como argumentos; solo envía cuatro casos conocidos a `127.0.0.1:8084` y, en modo `full`, `127.0.0.1:8085`. Los IDs de traza y todos los registros se etiquetan como sintéticos. Las APIs no tienen publicación al host; no cambies los enlaces de puertos ni añadas destinos.

## Controles de contenedor

Los servicios se ejecutan sin privilegios, con `cap_drop: ALL`, `no-new-privileges`, filesystem de solo lectura y límites de memoria, CPU y procesos. No montan archivos del host ni el socket Docker. Las redes internas de Docker no sustituyen una VM/host dedicado ni autorizan probar otros sistemas. Si Docker no está disponible, los laboratorios siguen describiendo alcance y evidencia, pero no se debe fingir una validación de runtime.

## Comprobaciones

```powershell
python -m unittest discover -s .\src\laboratorio\dmz-range\tests -v
docker compose config --quiet
```
