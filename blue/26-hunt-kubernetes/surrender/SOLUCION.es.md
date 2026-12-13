# Surrender — B26: Hunt Kubernetes

**English:** [English version](SOLUCION.md)

Ordena `kube-001` a `kube-006` por tiempo y agrupa por cluster, namespace y principal. La prioridad es regla `*/*` con alcance cluster (`kube-003/004`), seguida por elevación/token (`kube-001/002`), imagen sin firma (`kube-005`) y ausencia de default-deny (`kube-006`). Es señal de postura y no evidencia de explotación; anota qué logs de autorización y procedencia faltan.
