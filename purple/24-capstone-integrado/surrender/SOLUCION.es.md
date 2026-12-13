# Surrender — P24: Capstone integrado

**English:** [English version](SOLUCION.md)

Implementa la política mínima en `starter.py`:

```python
def may_read_record(subject, owner):
    return (
        isinstance(subject, str)
        and bool(subject.strip())
        and isinstance(owner, str)
        and bool(owner.strip())
        and subject == owner
    )
```

Ejecuta las pruebas desde `purple/24-capstone-integrado`. Deben permitir lectura del propietario y denegar identidad vacía, propietario vacío y lectura cruzada. Después:

1. Ejecuta `python src\laboratorio\cert-prep\verify_controls.py --full`.
2. Procesa los eventos con la solución de Blue 23; correlaciona únicamente pares que coincidan en `run_id` y `trace_id`.
3. Enlaza estados HTTP, política, eventos y flujos en el ticket; entrega el hallazgo a Blue y verifica el retest independiente.

Resultado esperado: la práctica registra el cruce 200 y la referencia lo deniega con 403; la ruta web sintética expuesta queda oculta en la referencia; propietario 200 y anónimo 401 se conservan. No atribuyas intención y no amplíes los destinos fijos del laboratorio.
