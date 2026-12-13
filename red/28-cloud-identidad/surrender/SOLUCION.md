**Spanish:** [Spoiler solution](SOLUCION.es.md)

# Surrender — R28: Cloud identity

`service-demo` changes from `resource.read` in `project-demo` to `resource.admin` in `tenant-demo` (`iam-003/004`); the approval record (`iam-005`) is missing. `analyst-7` has successful MFA from a managed device (`iam-001/006`), which does not establish a connection to the change. Recommend restricting permissions to the required resource, requiring an approved ticket, and retesting the policy on paper.
