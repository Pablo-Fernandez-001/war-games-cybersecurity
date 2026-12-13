**Spanish:** [Spoiler solution](SOLUCION.es.md)

# Surrender — R26: Original static-analysis CTF

Read `branching_demo_x86_64.s` as source; do not compile or execute it. `%rdi` is the argument; `test` followed by `jl` and `je` separates negative, zero, and positive values. `%eax` returns `-1`, `0`, or `1`, respectively. There are no system calls or memory accesses. Report this interpretation and its limit: reading one function does not establish a larger program's behavior.
