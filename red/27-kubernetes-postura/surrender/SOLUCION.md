**Spanish:** [Spoiler solution](SOLUCION.es.md)

# Surrender — R27: Kubernetes posture

All six events are synthetic. Prioritize the cluster-scoped binding with a `*/*` rule (`kube-003/004`); then limit automatic tokens (`kube-002`), require a non-root context and disable escalation (`kube-001`), verify image provenance (`kube-005`), and define default-deny with minimal exceptions (`kube-006`). No event proves abuse or cluster access.
