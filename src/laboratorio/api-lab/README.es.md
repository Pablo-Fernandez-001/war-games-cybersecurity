# API de práctica (datos ficticios)

**English:** [English version](README.md)

Servicio didáctico para `red/20` y `purple/20`. Solo usa dos registros sintéticos, dos tokens de laboratorio fijos y rutas GET de lectura. El modo inicial omite intencionalmente una comprobación de autorización entre registros; el modo `secure` incluye la política de referencia.

- `http://127.0.0.1:8082`: práctica con control incompleto.
- `http://127.0.0.1:8083`: referencia corregida (solo en el perfil Purple 20).
- `check_matrix.py`: pruebas fijas, sin host o ruta configurable.
- `compare_matrix.py`: compara solo los dos puertos locales anteriores.
- `tests/test_api.py`: pruebas unitarias del servidor.

Todos los nombres, tokens y registros son falsos. No cambies los scripts para apuntar a otros sistemas. Los eventos impresos por el servicio omiten tokens y datos de registro.
