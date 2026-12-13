# Surrender — R28: Identidad cloud

**English:** [English version](SOLUCION.md)

`service-demo` pasa de `resource.read` en `project-demo` a `resource.admin` en `tenant-demo` (`iam-003/004`); el registro de aprobación (`iam-005`) está ausente. El acceso de `analyst-7` muestra MFA satisfecho desde dispositivo gestionado (`iam-001/006`) y no prueba relación con el cambio. Recomienda reducir el permiso al recurso necesario, exigir ticket aprobado y retestar la política en papel.
