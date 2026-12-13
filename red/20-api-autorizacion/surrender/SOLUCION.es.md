# Surrender — R20: Matriz de autorización de API

**English:** [English version](SOLUCION.md)

1. Inicia solo `red/20` con `src\scripts\iniciar-laboratorio.ps1 -Equipo red -Numero 20`.
2. Ejecuta `python src\laboratorio\api-lab\check_matrix.py`. El caso del propietario y el anónimo deben dar `200` y `401`; el propietario de Alice leyendo el registro de Bob da `200` en el objetivo intencionalmente vulnerable, aunque el resultado seguro esperado es `403`.
3. El script debe terminar con código distinto de cero: compara con la matriz segura, por lo que señala el fallo cruzado. Los cuerpos y registros usan sujetos y datos sintéticos; no se registran tokens.
4. El retest de referencia está en el laboratorio Purple 20: allí la matriz debe ser `200, 403, 200, 401`. El control correcto comprueba identidad y propietario antes de devolver el registro.

No interpretes este caso fijo como una prueba de seguridad general de APIs ni apuntes herramientas a otro host.
