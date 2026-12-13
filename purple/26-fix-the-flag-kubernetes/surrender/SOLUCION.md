# Surrender — P26: Fix-the-Flag original

Para cada hallazgo del paquete, define una configuración corregida y prueba: `runAsNonRoot=true`, `allowPrivilegeEscalation=false`, token automático deshabilitado salvo necesidad justificada, RBAC limitado a recursos/verbos concretos y namespace, procedencia de imagen verificada, y default-deny con excepciones documentadas. La entrega es manifiesto propuesto y criterios de aceptación; no se despliega clúster ni se copian flags.
