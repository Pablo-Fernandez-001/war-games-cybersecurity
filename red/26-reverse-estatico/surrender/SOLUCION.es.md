# Surrender — R26: CTF original de análisis estático

**English:** [English version](SOLUCION.md)

Lee `branching_demo_x86_64.s` como fuente, sin compilar ni ejecutar. `%rdi` es el argumento; `test` seguido de `jl` y `je` separa negativo, cero y positivo. El valor de retorno en `%eax` es respectivamente `-1`, `0` o `1`. No hay llamadas al sistema ni acceso a memoria. Reporta esta interpretación y el límite: leer una función no prueba comportamiento de un programa mayor.
