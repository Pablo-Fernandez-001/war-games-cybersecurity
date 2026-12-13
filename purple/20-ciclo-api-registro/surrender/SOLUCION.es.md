# Surrender — P20: Ciclo API, registro y corrección

**English:** [English version](SOLUCION.md)

1. Inicia solo `purple/20` con `src\scripts\iniciar-laboratorio.ps1 -Equipo purple -Numero 20`.
2. Ejecuta `python src\laboratorio\api-lab\compare_matrix.py`. La práctica responde `200, 200, 200, 401`; la referencia endurecida responde `200, 403, 200, 401`. El cambio deliberado es denegar la lectura cruzada, preservando lectura propia y rechazo anónimo.
3. Correlaciona los cuatro casos con `docker compose logs api-practice api-reference`. Los eventos solo incluyen identidad sintética, identificador de registro, decisión HTTP y etiqueta `SYNTHETIC`; no deben registrar tokens.
4. El retest reproducible es volver a ejecutar el comparador y comprobar que la matriz completa pasa. La práctica evidencia un fallo específico y la referencia demuestra el control previsto; no demuestra seguridad de una API general.
