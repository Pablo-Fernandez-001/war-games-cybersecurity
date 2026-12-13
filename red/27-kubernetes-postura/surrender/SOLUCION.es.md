# Surrender — R27: Postura Kubernetes

**English:** [English version](SOLUCION.md)

Los seis eventos son sintéticos. Prioriza el binding de alcance `cluster` con regla `*/*` (`kube-003/004`); después limita el token automático (`kube-002`), exige contexto no-root y deshabilita elevación (`kube-001`), verifica procedencia de imagen (`kube-005`) y define default-deny con excepciones mínimas (`kube-006`). Ningún evento demuestra abuso o acceso al clúster.
