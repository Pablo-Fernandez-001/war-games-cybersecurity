# Surrender — R25: Assessment de DMZ multi-zona

**English:** [English version](SOLUCION.md)

1. En `compose.yaml`, confirma que solo `dmz-gateway-practice` publica `127.0.0.1:8084`; `dmz-api-practice` no tiene `ports` y solo pertenece a la red `application`.
2. Ejecuta `verify_matrix.py --mode practice`. Salud, propietario, identidad cruzada y anónimo devuelven 200 en este objetivo deliberadamente vulnerable. La lectura cruzada/anónima del registro `SYNTHETIC-ALPHA` es el hallazgo; no es una autorización segura.
3. La corrección debe comprobar identidad y propietario antes de devolver el registro; no basta con esconder la ruta o el backend.
4. El retest de referencia está en Purple 25 y debe mantener propietario 200, cruce 403 y anónimo 403. El gateway de práctica sirve solo al alcance loopback documentado.
