**Spanish:** [Spoiler solution](SOLUCION.es.md)

# Surrender — B26: Kubernetes hunt

Sort `kube-001` through `kube-006` by time and group by cluster, namespace, and principal. Prioritize the cluster-scoped `*/*` rule (`kube-003/004`), then privilege/token settings (`kube-001/002`), unsigned image (`kube-005`), and missing default-deny (`kube-006`). This is posture evidence, not proof of exploitation; note missing authorization and provenance logs.
