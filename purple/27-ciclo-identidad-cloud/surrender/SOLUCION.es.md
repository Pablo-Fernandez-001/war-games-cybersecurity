# Surrender — P27: Ciclo de identidad cloud

**English:** [English version](SOLUCION.md)

Permite únicamente lectura del recurso del proyecto con rol mínimo. El cambio a `resource.admin` en todo el tenant debe rechazarse si carece de ticket aprobado (`iam-004/005`). Blue detecta el cambio por principal/tiempo; Red documenta el control sin llamar a una nube; Purple valida aprobación, scope y retest sobre la secuencia sintética.
