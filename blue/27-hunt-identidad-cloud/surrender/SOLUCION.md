**Spanish:** [Spoiler solution](SOLUCION.es.md)

# Surrender — B27: Cloud identity hunt

The relevant sequence is `iam-003` scoped read, `iam-004` tenant-admin privilege, and `iam-005` missing approval. Group by `principal=service-demo`, tenant, and time; alert on a privilege change without a ticket. `analyst-7` is a separate identity; its logins neither attribute the change nor prove compromise.
