**Spanish:** [Spoiler solution](SOLUCION.es.md)

# Surrender — P27: Cloud identity cycle

Allow only project-resource reads with a minimum role. Reject tenant-wide `resource.admin` without an approved ticket (`iam-004/005`). Blue detects the change by principal/time; Red documents the control without calling a cloud provider; Purple validates approval, scope, and retest against the synthetic sequence.
