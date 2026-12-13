import json
import argparse
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]

# Each row: folder, title, objective, exercise, expected result, artifact, Compose profile.
LABS_ES = {
    "red": [
        ("00-patito", "Patito: alcance y observación", "Practicar alcance y observación HTTP permitida.", "Consulta solo la página inicial local y registra estado, contenido y alcance.", "El objetivo autorizado es únicamente loopback; una observación no demuestra impacto fuera de ese alcance.", "", "red-00"),
        ("01-principiante", "HTTP sin adivinar", "Documentar respuestas de rutas expresamente conocidas.", "Compara `/` y `/health` en el objetivo local; anota método, estado y tipo de contenido.", "Las dos rutas documentadas son evidencia reproducible; no es necesario buscar rutas adicionales.", "", "red-01"),
        ("02-intermedio", "Configuración de demostración", "Identificar una divulgación deliberada de datos ficticios.", "Consulta `/public-config` solo en el objetivo local y registra por qué `DEMO-NOT-A-SECRET` no es una credencial.", "La configuración pública y `debug` ilustran exposición; el dato está marcado como sintético.", "", "red-02"),
        ("03-avanzado", "Lectura de flujos offline", "Analizar metadatos de red sin generar tráfico.", "Agrupa filas por origen y describe la secuencia temporal de la muestra sintética.", "El análisis identifica patrones y limitaciones, no una identidad ni una intrusión real.", "../../src/laboratorio/sintetico/red/flows.csv", ""),
        ("04-hijacked-day", "Hijacked Day: informe", "Redactar un hallazgo autorizado y acotado.", "Usa la cronología sintética para redactar impacto, evidencia mínima, mitigación y retest.", "El informe separa hechos de hipótesis y no atribuye un actor.", "../../src/laboratorio/sintetico/incidente/cronologia.jsonl", ""),
        ("05-cabeceras-http", "Inventario de cabeceras", "Revisar controles HTTP sin explotar entradas.", "Compara las cabeceras observables del objetivo didáctico y formula una recomendación.", "Los controles se informan como brechas de configuración, no como prueba de explotación.", "", "red-05"),
        ("06-modelado-amenazas", "Modelado de amenazas", "Definir activos, límites y abuso potencial en un sistema ficticio.", "Dibuja los límites de confianza de una aplicación de ejemplo y prioriza tres riesgos.", "Cada riesgo incluye activo, condición, impacto y control; no incluye una cadena de ataque.", "", ""),
        ("07-identidad-segura", "Revisión de identidad", "Evaluar requisitos de autenticación y sesión de forma documental.", "Revisa una política ficticia de MFA, expiración y recuperación; señala controles faltantes.", "La revisión recomienda MFA resistente al phishing, sesiones limitadas y recuperación auditable.", "", ""),
        ("08-validacion-entradas", "Revisión de validación", "Encontrar fallos de validación mediante revisión de código inocuo.", "Inspecciona un pseudocódigo de formulario y anota límites, tipos y errores esperables.", "La validación se realiza en servidor, con allowlist y mensajes que no revelan detalles internos.", "", ""),
        ("09-api-contratos", "API: contrato documentado", "Revisar un contrato ficticio sin enumerar servicios.", "Evalúa métodos, autorización declarada y minimización de respuestas en un contrato de ejemplo.", "Cada operación tiene autorización explícita y devuelve solo los campos necesarios.", "", ""),
        ("10-redes-segmentadas", "Segmentación: diseño", "Analizar una topología autorizada sin probar otras redes.", "Dibuja los servicios del Compose y etiqueta exposición local, red interna y servicio sin red.", "El diagrama distingue host, loopback, red interna y `network_mode: none`.", "", ""),
        ("11-dns-forense", "DNS: análisis de registros", "Interpretar registros DNS sintéticos offline.", "Agrupa las consultas por nombre y cliente en la muestra DNS; identifica repetición temporal y separa dato observado de hipótesis.", "Los nombres usan dominios reservados para documentación; los patrones sirven para practicar triage y nunca deben consultarse externamente.", "../../src/laboratorio/sintetico/dns/queries.csv", ""),
        ("12-ble-sintetico", "BLE: lectura offline", "Interpretar campos BLE ficticios sin acceder a radios.", "Compara UUID, RSSI y etiquetas de los registros sintéticos.", "RSSI no prueba ubicación y las etiquetas no identifican un dispositivo real.", "../../src/laboratorio/sintetico/bluetooth/anuncios.jsonl", ""),
        ("13-codificacion", "Codificación no es cifrado", "Reconocer formatos reversibles con datos inocuos.", "Decodifica localmente la cadena de práctica y explica su límite de confidencialidad.", "Base64 es reversible y no protege secretos.", "../../src/laboratorio/sintetico/decodificacion/mensaje.txt", ""),
        ("14-assembly-estatico", "Assembly estático", "Seguir registros y flujo de control en código benigno.", "Anota los argumentos y el valor de retorno de la función de suma sin ejecutarla.", "La función suma dos enteros y retorna; la muestra no permite inferir comportamiento malicioso.", "../../src/laboratorio/sintetico/reverse/suma_x86_64.s", ""),
        ("15-cloud-iam-tabletop", "Cloud IAM tabletop", "Revisar permisos ficticios sin acceder a una nube.", "Inspecciona una política de ejemplo e identifica permisos excesivos por principio de mínimo privilegio.", "La recomendación reduce permisos y requiere aprobación; no se hacen llamadas a proveedores.", "", ""),
        ("16-config-contenedores", "Configuración de contenedores", "Inspeccionar configuración local de Compose.", "Revisa puertos, redes, usuario, capacidades, montajes y límites de recursos.", "Los servicios no usan modo privilegiado, socket Docker ni puertos públicos.", "", ""),
        ("17-secretos-sinteticos", "Manejo de secretos", "Identificar valores ficticios y diseñar un flujo de manejo seguro.", "Clasifica los campos marcados `SYNTHETIC`; propone rotación y eliminación para un caso hipotético.", "No se copia ningún valor a sistemas externos; los secretos reales no deben estar en logs.", "../../src/laboratorio/sintetico/datos/records.jsonl", ""),
        ("18-informe-profesional", "Informe profesional", "Comunicar hallazgos con evidencia proporcional.", "Convierte una observación local en resumen ejecutivo, impacto, evidencia y recomendación.", "El informe incluye alcance, severidad razonada y pasos de retest verificables.", "", ""),
        ("19-capstone-red", "Capstone Red: evaluación segura", "Integrar alcance, observación y comunicación en una simulación.", "Analiza únicamente el paquete ficticio, registra acciones permitidas y entrega un informe.", "No hay acceso lateral, evasión ni extracción; se entrega un hallazgo reproducible y remediable.", "../../src/laboratorio/sintetico/incidente/cronologia.jsonl", ""),
        ("20-api-autorizacion", "Matriz de autorización de API local", "Verificar cuatro decisiones de autorización en un objetivo local con identidades y registros ficticios.", "Ejecuta `python src\\laboratorio\\api-lab\\check_matrix.py`; clasifica cada respuesta con la matriz de acceso y documenta solo evidencia sintética. El código de salida distinto de cero es esperado si detecta el caso cruzado.", "La prueba confirma que el usuario propietario puede leer su registro, que otro usuario no debe poder leerlo y que la ausencia de identidad debe rechazarse. El objetivo inicial muestra intencionalmente un control faltante.", "../../src/laboratorio/api-lab/README.md", "red-20"),
        ("21-handoff-guiado", "Handoff guiado de un hallazgo", "Completar un ciclo autorizado con pasos explícitos, desde la prueba conocida hasta el retest.", "Ejecuta la matriz fija de Red 20, entrega al equipo Blue el estado cruzado observado y usa Purple 21 para verificar el rechazo y la lectura propietaria. No cambies el alcance ni los casos.", "La ficha conserva alcance, estados 200/200/200/401 en práctica, propietario ficticio, handoff y retest 200/403/200/401 en referencia.", "../../src/laboratorio/api-lab/README.md", "red-21"),
        ("22-evidencia-ambigua", "Paquete de evidencia contradictoria", "Analizar evidencia de varios servicios con timestamps, versiones y trazas parcialmente inconsistentes.", "Revisa `scope.json`, `web-events.jsonl`, `api-events.jsonl` y `flows.csv`; separa observación, hipótesis y datos que no pueden correlacionarse. Entrega solo un informe analítico, sin probar ni corregir servicios.", "El informe identifica la lectura cruzada 200 en la práctica, el rechazo 403 en referencia y la exposición sintética web; conserva incertidumbres de run_id/trace_id y no atribuye intención.", "../../src/laboratorio/cert-prep/evidence", ""),
        ("23-verificacion-multipunto", "Verificación multipunto local", "Ejecutar pruebas fijas en dos servicios locales y evaluar el resultado sin ampliar el alcance.", "Inicia el perfil red-23 y ejecuta `python src\\laboratorio\\cert-prep\\verify_controls.py --practice`; compara la ruta web conocida y la matriz API con el criterio de aceptación.", "La prueba reproduce únicamente los estados esperados del objetivo local y genera evidencia etiquetada; cualquier diferencia se reporta sin reintentos expansivos.", "../../src/laboratorio/cert-prep/README.md", "red-23"),
        ("24-assessment-integrado", "Assessment integrado con handoff", "Integrar alcance, evidencia web/API, incertidumbre y coordinación de retest en un ejercicio local.", "En red-24 ejecuta `python src\\laboratorio\\cert-prep\\verify_controls.py --practice`, correlaciona sus trazas con el paquete sintético y redacta un hallazgo reproducible; entrega el caso a Blue 24 y completa el retest Purple 24 contra los servicios corregidos.", "Se conserva evidencia mínima, se distingue práctica de referencia, el handoff tiene criterio de cierre y el retest confirma propietario permitido, acceso cruzado denegado y rutas web endurecidas.", "../../src/laboratorio/cert-prep/README.md", "red-24"),
        ("25-dmz-multizona", "Assessment de DMZ multi-zona", "Evaluar un servicio local con gateway publicado solo en loopback y API privada.", "Inicia red-25; dibuja DMZ y zona de aplicación desde Compose y ejecuta `python src\\laboratorio\\dmz-range\\verify_matrix.py --mode practice`. No uses escáneres ni cambies el destino fijo.", "El gateway expone únicamente el puerto loopback 8084; la API no publica puertos; el caso sintético de acceso cruzado devuelve 200 en práctica y queda documentado como hallazgo.", "../../src/laboratorio/dmz-range/README.md", "red-25"),
        ("26-reverse-estatico", "CTF original: análisis estático benigno", "Inferir el flujo de control de una función x86-64 no maliciosa a partir de assembly fuente.", "Lee `branching_demo_x86_64.s` sin compilar ni ejecutar; identifica entradas, ramas, retornos y límites de confianza para cada caso.", "El ejemplo solo clasifica valores y retorna códigos constantes; no contiene payload, explotación ni comportamiento de sistema.", "../../src/laboratorio/sintetico/reverse/branching_demo_x86_64.s", ""),
        ("27-kubernetes-postura", "Revisión de postura Kubernetes", "Analizar configuración y eventos sintéticos de clúster para priorizar controles de identidad, workload y red.", "Revisa `kubernetes-audit.jsonl`; clasifica exposición de permisos, token montado, imagen sin firma y ausencia de política por impacto y evidencia.", "Se proponen mínimo privilegio, contexto no-root, revisión de procedencia y política de red por defecto; no se inicia ni contacta ningún clúster.", "../../src/laboratorio/cert-prep/evidence/kubernetes-audit.jsonl", ""),
        ("28-cloud-identidad", "Assessment de identidad cloud", "Revisar una secuencia sintética de cambios de permisos y aprobaciones sin acceder a proveedores cloud.", "Correlaciona `cloud-identity-events.jsonl` por principal, tiempo y ticket; redacta el hallazgo de privilegio y la evidencia que falta.", "El cambio administrativo de alcance tenant sin aprobación es una brecha de control; no prueba uso indebido ni identidad real.", "../../src/laboratorio/cert-prep/evidence/cloud-identity-events.jsonl", ""),
        ("29-capstone-dmz", "Capstone Red: DMZ, evidencia y retest", "Completar un assessment acotado en una topología multi-zona con hallazgo, comunicación y retest controlado.", "Inicia red-29, ejecuta la matriz `--mode full`, correlaciona solo los logs del perfil elegido y entrega el hallazgo a Blue 29 y Purple 29 para decisión y retest.", "El reporte conserva alcance loopback, evidencia sintética, exposición del caso de práctica, denegación 403 de la referencia y diagrama de redes; ningún servicio backend está publicado en el host.", "../../src/laboratorio/dmz-range/README.md", "red-29"),
    ],
    "blue": [
        ("00-patito", "Patito: triage de eventos", "Leer eventos sintéticos y separar alerta de incidente confirmado.", "Ejecuta el analizador local y verifica el recuento y la etiqueta `SYNTHETIC`.", "La lectura sensible es simulada; se pide contexto antes de escalar.", "../../src/laboratorio/blue/data/events.jsonl", "blue-00"),
        ("01-principiante", "Línea base web", "Reconocer eventos normales y anómalos en registros de práctica.", "Compara los eventos de health-check con la lectura de configuración simulada.", "El patrón requiere triage pero no prueba una brecha real.", "../../src/laboratorio/blue/data/events.jsonl", "blue-01"),
        ("02-intermedio", "Cabeceras y hardening", "Verificar controles de una respuesta web local.", "Inspecciona la respuesta endurecida en `127.0.0.1:8081` y anota cabeceras presentes.", "Se observan CSP restrictiva, nosniff y protección de framing.", "", "blue-02"),
        ("03-avanzado", "Calidad de eventos", "Validar integridad básica de logs estructurados.", "Revisa el JSONL, identifica campos ausentes y propone validación sin almacenar secretos.", "Cada registro debe parsearse, llevar tipo de evento y evitar datos sensibles.", "", "blue-03"),
        ("04-hijacked-day", "Hijacked Day: triage", "Construir una cronología de un caso ficticio.", "Ordena los eventos sintéticos y separa observaciones, decisiones e inferencias.", "La cronología conserva etiquetas sintéticas y no atribuye un actor.", "../../src/laboratorio/sintetico/incidente/cronologia.jsonl", ""),
        ("05-flujos-red", "Flujos de red offline", "Evaluar señales de tráfico a partir de metadatos ficticios.", "Agrupa por cliente y calcula el intervalo de solicitudes desconocidas.", "Tres rutas desconocidas en cuatro segundos merecen revisión, no atribución.", "../../src/laboratorio/sintetico/red/flows.csv", ""),
        ("06-ble-offline", "BLE: telemetría", "Interpretar campos de anuncios sin capturar radio.", "Etiqueta UUID y RSSI sintéticos y documenta qué no se puede inferir.", "No se deduce ubicación ni identidad de registros ficticios.", "../../src/laboratorio/sintetico/bluetooth/anuncios.jsonl", ""),
        ("07-reglas-deteccion", "Lógica de detección", "Escribir una regla legible sobre eventos sintéticos.", "Define condición, ventana temporal, severidad y exclusiones benignas en pseudocódigo.", "La regla debe explicar por qué alerta y cómo se evita alertar por health-check.", "../../src/laboratorio/blue/data/events.jsonl", ""),
        ("08-investigacion-incidente", "Investigación inicial", "Practicar preservación de evidencia y escalamiento.", "Usa la cronología y redacta qué conservarías, a quién avisarías y qué falta saber.", "Se preservan registros, se valida el alcance y se evitan cambios destructivos.", "../../src/laboratorio/sintetico/incidente/cronologia.jsonl", ""),
        ("09-proteccion-datos", "Minimización de datos", "Reducir riesgo de exposición en telemetría ficticia.", "Clasifica los campos del dataset y propone enmascarado y retención.", "No se registran secretos; solo se conservan campos necesarios durante plazo definido.", "../../src/laboratorio/sintetico/datos/records.jsonl", ""),
        ("10-hardening-docker", "Hardening de Docker", "Revisar controles locales de contenedores.", "Inspecciona `compose.yaml` y registra límites, puertos, capacidades y red.", "El objetivo corre sin privilegios, con loopback y límites explícitos.", "", ""),
        ("11-identidad-logs", "Logs de identidad", "Diseñar triage para eventos de autenticación ficticios.", "Clasifica una secuencia hipotética de éxito, fallo y MFA sin usar credenciales reales.", "Se investiga contexto y frecuencia; nunca se recopilan contraseñas.", "", ""),
        ("12-gestion-vulnerabilidades", "Gestión de vulnerabilidades", "Priorizar hallazgos con contexto de negocio.", "Ordena tres hallazgos ficticios por exposición, impacto, mitigación disponible y propietario.", "La prioridad no depende solo de una puntuación; se documenta riesgo y fecha.", "", ""),
        ("13-modelado-amenazas", "Amenazas y controles", "Mapear amenazas a controles preventivos y detectivos.", "Construye una matriz de activo, evento, control y evidencia para una app inventada.", "La matriz separa prevención, detección, respuesta y limitaciones.", "", ""),
        ("14-ransomware-tabletop", "Ransomware tabletop", "Practicar respuesta sin ejecutar malware ni modificar archivos.", "Analiza la telemetría marcada como sintética y redacta contención y recuperación.", "Se preserva evidencia, se activa el plan y se valida restauración desde copia limpia.", "../../src/laboratorio/sintetico/ransomware/telemetria.jsonl", ""),
        ("15-cloud-iam-review", "Cloud IAM review", "Validar revisión de permisos en papel.", "Evalúa una política ficticia de permisos y registra separación de funciones.", "Los permisos se minimizan y se revisan; no se realizan cambios en nubes reales.", "", ""),
        ("16-revision-codigo", "Revisión estática de código", "Reconocer prácticas seguras en fuente pequeño e inocuo.", "Lee el ejemplo de assembly y explica función, registros y límites del análisis.", "Se analiza estáticamente; no se ejecuta ni se convierte en payload.", "../../src/laboratorio/sintetico/reverse/suma_x86_64.s", ""),
        ("17-ajuste-alertas", "Ajuste de alertas", "Reducir falsos positivos con casos benignos sintéticos.", "Añade un control benigno a la hipótesis de detección y evalúa su efecto.", "La regla distingue health-check de la lectura simulada y explica la decisión.", "../../src/laboratorio/blue/data/events.jsonl", ""),
        ("18-validacion-purple", "Validación Purple", "Comprobar detección y mitigación con un caso repetible.", "Define precondición, señal esperada, evidencia y criterio de retest.", "Un test cubre positivo y negativo y mantiene alcance local.", "", ""),
        ("19-capstone-blue", "Capstone Blue: respuesta", "Coordinar triage, decisión y comunicación en tabletop.", "Analiza la cronología ficticia, redacta decisión de escalamiento y plan de mejora.", "La respuesta es proporcional, reversible y basada en evidencia sintética.", "../../src/laboratorio/sintetico/incidente/cronologia.jsonl", ""),
        ("20-parser-eventos", "Parser de telemetría ruidosa", "Implementar un parser reproducible que normalice timestamps y descarte o aísle eventos malformados y duplicados.", "Desde `blue/20-parser-eventos`, completa `starter.py` y ejecuta `python -m unittest discover -s tests -v`; conserva trazabilidad de descartes, compara controles y justifica los resultados.", "El parser produce una cronología ordenada, conserva IDs y contabiliza duplicados y registros inválidos; las pruebas positivas y negativas pasan.", "data/events.jsonl", ""),
        ("21-cierre-guiado", "Cierre guiado de incidente", "Seguir un runbook explícito desde una alerta conocida hasta evidencia, handoff y retest.", "Usa la ficha sintética de Red 21, verifica los cuatro eventos de la matriz, clasifica el caso como control fallido y entrega un ticket a Purple 21 para el retest.", "El ticket conserva IDs de evento, estado observado, responsable ficticio, condición de parada y resultado corregido; no contiene credenciales ni datos reales.", "../../src/laboratorio/cert-prep/evidence", ""),
        ("22-triage-evidencia-ambigua", "Triage de evidencia ambigua", "Evaluar señales correlacionadas con timestamps y resultados parcialmente contradictorios.", "Analiza el paquete compartido y elabora una cronología con confianza por conclusión; distingue duplicados, ruido benigno, ejecución de práctica y retest de referencia. No escribas código ni cambies controles.", "El análisis identifica el caso cruzado de práctica y la diferencia de versión/run_id; reporta qué evidencia adicional pediría antes de declarar incidente.", "../../src/laboratorio/cert-prep/evidence", ""),
        ("23-correlacion-multifuente", "Correlación multifuente", "Implementar un parser para normalizar y correlacionar eventos web/API sintéticos.", "Desde `blue/23-correlacion-multifuente`, completa `starter.py` y ejecuta `python -m unittest discover -s tests -v`; conserva procedencia, normaliza UTC, deduplica por fuente e identifica correlaciones solo cuando coinciden run_id y trace_id.", "Las pruebas cubren orden temporal, precisión fraccionaria, registros inválidos, duplicados, trazas no correlacionables y el paquete real de muestra.", "../../src/laboratorio/cert-prep/evidence", ""),
        ("24-respuesta-integrada", "Respuesta integrada y retest", "Conducir triage reproducible en varios servicios desde señal inicial hasta cierre y retest Purple.", "Ejecuta la solución del parser Blue 23 sobre el paquete, compara la matriz de Red 24, redacta cronología/impacto/contención reversible y entrega criterios de retest a Purple 24.", "Se confirma el evento cruzado de práctica, se evita atribución no sustentada, el control corregido pasa positivos y negativos y el ticket documenta evidencia, riesgo residual y cierre.", "../../src/laboratorio/cert-prep/README.md", ""),
        ("25-deteccion-dmz", "Detección en DMZ segmentada", "Correlacionar eventos de gateway y API en una topología local con práctica y referencia endurecida.", "Inicia blue-25; ejecuta la matriz fija `--mode full`, revisa `docker compose logs dmz-gateway-practice dmz-api-practice dmz-gateway-reference dmz-api-reference` y correlaciona `trace_id`, decisión y zona.", "La evidencia registra práctica 200 frente a referencia 403 para acceso cruzado, conserva lectura propia 200 y no incluye cuerpos sensibles; el backend permanece sin puerto publicado.", "../../src/laboratorio/dmz-range/README.md", "blue-25"),
        ("26-hunt-kubernetes", "Hunt de auditoría Kubernetes", "Priorizar señales de identidad, permisos y configuración de workloads a partir de auditoría sintética.", "Analiza `kubernetes-audit.jsonl`, construye timeline, enlaza cada conclusión con event_id y separa riesgo de abuso confirmado.", "El caso prioritario combina regla amplia, scope cluster y falta de aprobación; el informe identifica señales ausentes y medidas preventivas sin atribuir actividad.", "../../src/laboratorio/cert-prep/evidence/kubernetes-audit.jsonl", ""),
        ("27-hunt-identidad-cloud", "Hunt de identidad cloud", "Detectar cambios de privilegio y brechas de aprobación a partir de eventos cloud ficticios.", "Agrupa `cloud-identity-events.jsonl` por principal; compara permisos previos/posteriores, ventana temporal y ticket de cambio.", "El principal de servicio amplía permisos a tenant sin ticket aprobado; la alerta es una hipótesis priorizada, no evidencia de intrusión.", "../../src/laboratorio/cert-prep/evidence/cloud-identity-events.jsonl", ""),
        ("28-triage-ai", "Triage de servicio AI", "Evaluar eventos sintéticos de recuperación, autorización de herramientas y redacción de datos.", "Analiza `ai-service-events.jsonl`; identifica las decisiones seguras, el contexto faltante y el punto que requiere revisión humana.", "Se reconoce la denegación de herramienta, la redacción y la solicitud de revisión; el dataset no contiene prompts de explotación ni datos reales.", "../../src/laboratorio/cert-prep/evidence/ai-service-events.jsonl", ""),
        ("29-capstone-soc-dmz", "Capstone Blue: incidente en DMZ", "Conducir triage, correlación, handoff y retest en una aplicación multi-zona aislada.", "Inicia blue-29; ejecuta `verify_matrix.py --mode full`, correlaciona los logs por trace_id y entrega a Purple 29 una recomendación de control con criterio de cierre.", "El ticket enlaza caso de práctica, referencia corregida, IDs de eventos, alcance y riesgo residual; el retest prueba accesos permitidos y denegados sin ampliar destinos.", "../../src/laboratorio/dmz-range/README.md", "blue-29"),
    ],
    "purple": [
        ("00-patito", "Patito: Red ↔ Blue", "Correlacionar una observación local con telemetría y control.", "Compara `/public-config` en el objetivo didáctico y la referencia endurecida.", "El comportamiento cambia de respuesta 200 con dato falso a 404 con controles defensivos.", "", "purple-00"),
        ("01-principiante", "Prueba de aceptación web", "Definir un test común para hallazgo y remediación.", "Acordar entre equipos resultado observado, señal esperada y evidencia de cierre.", "La verificación es repetible y no consulta ningún host fuera de loopback.", "", "purple-01"),
        ("02-intermedio", "Validación de hardening", "Comparar exposición y cabeceras antes/después.", "Valida respuesta de los dos servicios y redacta un criterio de no regresión.", "El test verifica ruta, estado y cabeceras sin depender de un escáner.", "", "purple-02"),
        ("03-avanzado", "Correlación de eventos", "Validar una alerta con evidencia sintética.", "Contrasta el JSONL, el analizador y la explicación de Red.", "La alerta se reproduce y los eventos benignos quedan documentados.", "../../src/laboratorio/blue/data/events.jsonl", "purple-03"),
        ("04-hijacked-day", "Hijacked Day: coordinación", "Cerrar un ejercicio con timeline, controles y retest.", "Integra cronología sintética y hallazgos, sin cadena de intrusión real.", "El informe relaciona señal, evidencia, control y acción de seguimiento.", "../../src/laboratorio/sintetico/incidente/cronologia.jsonl", ""),
        ("05-flujos-y-alertas", "Validación de flujos", "Probar una hipótesis de detección sobre datos offline.", "Compara la secuencia de `client-B` con un evento benigno y anota falsos positivos.", "El patrón se marca para revisión, no como certeza de ataque.", "../../src/laboratorio/sintetico/red/flows.csv", ""),
        ("06-ble-privacidad", "BLE y privacidad", "Validar interpretación prudente de registros BLE.", "Contrasta la interpretación Red y Blue de UUID, RSSI y origen.", "La prueba no identifica personas ni dispositivos reales.", "../../src/laboratorio/sintetico/bluetooth/anuncios.jsonl", ""),
        ("07-codificacion-segura", "Decodificación controlada", "Validar proceso local de manejo de datos codificados.", "Decodifica la muestra inocua localmente y revisa cómo se reporta el hallazgo.", "Se demuestra que codificación no cifra y no se suben datos.", "../../src/laboratorio/sintetico/decodificacion/mensaje.txt", ""),
        ("08-analisis-estatico", "Revisión assembly", "Revisar interpretación independiente de un ejemplo benigno.", "Compara la lectura de registros de Red y Blue y registra discrepancias.", "El consenso describe una suma; se anotan límites del análisis.", "../../src/laboratorio/sintetico/reverse/suma_x86_64.s", ""),
        ("09-datos-minimos", "Datos mínimos", "Validar que informes y telemetría no filtren valores.", "Revisa campos sintéticos y comprueba política de minimización y retención.", "La evidencia conserva contexto sin incluir credenciales o PII.", "../../src/laboratorio/sintetico/datos/records.jsonl", ""),
        ("10-segmentacion", "Revisión de segmentación", "Contrastar diseño de red con exposición configurada.", "Dibuja servicios y verifica límites documentales de Compose.", "Se distingue red interna del aislamiento de VM y del acceso loopback.", "", ""),
        ("11-identidad-y-alertas", "Identidad y alertas", "Alinear control de identidad con señal de detección.", "Valida en tabletop una política MFA ficticia y su evidencia de auditoría.", "No se usan credenciales ni se prueban cuentas; se define un test de control.", "", ""),
        ("12-copias-y-recuperacion", "Recuperación verificable", "Probar coordinación de continuidad sin afectar datos reales.", "Diseña un retest de restauración y asigna evidencia y responsables ficticios.", "La copia se valida en entorno limpio y se conserva la cadena de decisión.", "../../src/laboratorio/sintetico/ransomware/telemetria.jsonl", ""),
        ("13-cloud-controles", "Controles Cloud", "Relacionar permisos mínimos, logging y alertas en tabletop.", "Revisa una arquitectura inventada y mapea control preventivo y evidencia.", "No se accede a proveedores; se documentan límites y responsables.", "", ""),
        ("14-politica-web", "Política web", "Validar una política de cabeceras sin introducir contenido ejecutable.", "Revisa CSP, nosniff y protección de framing en el servicio endurecido.", "La política es restrictiva para el objetivo estático y no rompe funciones necesarias.", "", "purple-14"),
        ("15-telemetria", "Cobertura de telemetría", "Encontrar brechas de observabilidad frente a un escenario ficticio.", "Alinea eventos requeridos con fuentes disponibles y señala huecos.", "Cada conclusión identifica evidencia ausente y alternativa de detección.", "", ""),
        ("16-priorizacion", "Priorización de hallazgos", "Acordar severidad y mitigación con contexto.", "Red presenta impacto, Blue presenta controles y Purple acuerda el retest.", "El cierre tiene responsable, fecha, riesgo residual y evidencia.", "", ""),
        ("17-respuesta-coordinada", "Respuesta coordinada", "Ensayar responsabilidades de respuesta en una simulación.", "Distribuye roles, comunicación y condiciones de parada para un caso ficticio.", "La contención es reversible, autorizada y preserva evidencia.", "../../src/laboratorio/sintetico/incidente/cronologia.jsonl", ""),
        ("18-regresion", "Pruebas de regresión", "Asegurar que un arreglo no reintroduce exposición.", "Escribe criterios positivos y negativos para la referencia endurecida.", "La prueba comprueba comportamiento seguro y controles sin tráfico externo.", "", ""),
        ("19-capstone-purple", "Capstone Purple: día de incidente", "Integrar alcance, detección, respuesta y mejora en un tabletop.", "Usa los artefactos sintéticos, construye timeline y acuerda acciones de retest.", "Se entrega informe trazable, mitigación, responsable ficticio y cierre.", "../../src/laboratorio/sintetico/incidente/cronologia.jsonl", ""),
        ("20-ciclo-api-registro", "Ciclo API: prueba, evento y corrección", "Demostrar el ciclo Red→Blue→Purple en una API local de datos ficticios.", "Ejecuta `python src\\laboratorio\\api-lab\\compare_matrix.py`; correlaciona los resultados con `docker compose logs api-practice api-reference`, identifica el control faltante y valida que la referencia mantenga acceso propietario y deniegue el acceso cruzado.", "El acceso propio sigue funcionando, el acceso cruzado se deniega, el evento queda registrado sin secretos y el retest automatizado pasa contra la referencia corregida.", "../../src/laboratorio/api-lab/README.md", "purple-20"),
        ("21-ciclo-guiado", "Ciclo guiado Red→Blue→Purple", "Completar con runbook el ciclo de una prueba conocida, su señal defensiva, corrección y retest.", "Inicia el perfil purple-21 y desde la raíz ejecuta `python src\\laboratorio\\api-lab\\compare_matrix.py`; relaciona cada resultado con el evento sintético y completa la ficha de handoff usando el orden indicado.", "Se conserva evidencia de propietario 200, acceso cruzado de práctica 200 y referencia 403, anónimo 401, responsable y criterio de cierre.", "../../src/laboratorio/api-lab/README.md", "purple-21"),
        ("22-revision-ambigua", "Revisión Purple de evidencia ambigua", "Resolver contradicciones entre logs, flujos y política sin sobreinterpretar la evidencia.", "Revisa el paquete compartido, contrasta conclusiones Red y Blue y entrega una decisión documentada con confianza, limitaciones y prueba pendiente; no ejecutes retest.", "La decisión distingue la práctica de la referencia, conserva las dudas por versión y no etiqueta una anomalía como intrusión confirmada.", "../../src/laboratorio/cert-prep/evidence", ""),
        ("23-regresion-multipunto", "Regresión multipunto", "Verificar controles positivos y negativos en dos aplicaciones locales.", "Inicia purple-23 y ejecuta `python src\\laboratorio\\cert-prep\\verify_controls.py --full`; compara web/API de práctica y referencia y explica cada diferencia con evidencia.", "La referencia oculta la configuración sintética, permite lecturas propietarias y rechaza acceso cruzado/anónimo; las pruebas se limitan a cuatro puertos loopback fijos.", "../../src/laboratorio/cert-prep/README.md", "purple-23"),
        ("24-capstone-integrado", "Capstone D4/T3: evaluación y retest", "Integrar Red, Blue y Purple en una evaluación local con evidencia ambigua, mitigación y retest independiente.", "Completa `starter.py` para que solo el propietario pueda leer un registro; desde `purple/24-capstone-integrado` ejecuta `python -m unittest discover -s tests -v`; corre las matrices fijas de Red 24 y Purple 24, procesa el paquete con Blue 23, registra el handoff y verifica criterios positivos/negativos; entrega informe técnico y resumen ejecutivo.", "El cierre enlaza evidencia de varios servicios, política, logs y pruebas; la política niega acceso cruzado/anónimo y conserva el acceso propio, la referencia pasa regresión y el informe documenta incertidumbre/riesgo residual.", "../../src/laboratorio/cert-prep/README.md", "purple-24"),
        ("25-purple-dmz", "Purple: validación independiente de DMZ", "Validar topología DMZ, detección y control de autorización con evidencia desde ambos extremos.", "Inicia purple-25; ejecuta `verify_matrix.py --mode full`, captura los logs sintéticos, define criterio de detección y comprueba la referencia con acceso propio y cruzado.", "Se conserva evidencia Red/Blue correlacionada; práctica expone el registro ficticio y referencia lo deniega; el ticket incluye retest reproducible y riesgo residual.", "../../src/laboratorio/dmz-range/README.md", "purple-25"),
        ("26-fix-the-flag-kubernetes", "Fix-the-Flag original: hardening Kubernetes", "Convertir una revisión de postura sintética en controles preventivos, evidencia de auditoría y prueba de regresión.", "Usa `kubernetes-audit.jsonl`; propone el manifiesto endurecido y un test de aceptación por cada hallazgo, sin levantar clúster ni copiar retos de terceros.", "Los controles cubren no-root, privilegios mínimos, token no automático, RBAC acotado, procedencia de imagen y default-deny; cada uno tiene evidencia verificable.", "../../src/laboratorio/cert-prep/evidence/kubernetes-audit.jsonl", ""),
        ("27-ciclo-identidad-cloud", "Purple: ciclo de identidad cloud", "Alinear cambio de permisos, aprobación, detección y retest sobre un escenario cloud totalmente sintético.", "Contrasta `cloud-identity-events.jsonl` con la política de aprobación; crea un test que acepte el cambio acotado y rechace el alcance tenant sin ticket.", "Red, Blue y Purple comparten el mismo principal y ventana; la mitigación exige mínimo privilegio y aprobación trazable, sin usar cuentas o APIs reales.", "../../src/laboratorio/cert-prep/evidence/cloud-identity-events.jsonl", ""),
        ("28-validacion-ai", "Validación Purple de controles AI", "Validar aislamiento de tenant, autorización de herramientas y minimización de datos mediante eventos sintéticos.", "Revisa `ai-service-events.jsonl`; define casos positivos/negativos para scope, tool authorization, redacción y escalamiento humano.", "Cada decisión segura tiene señal observable; una condición con contexto faltante se escala sin intentar evadir controles ni introducir prompts de ataque.", "../../src/laboratorio/cert-prep/evidence/ai-service-events.jsonl", ""),
        ("29-capstone-rango-integrado", "Capstone Purple: rango multi-zona", "Integrar assessment autorizado, monitoreo, remediación y retest independiente en un rango Docker segmentado.", "Inicia purple-29; ejecuta la matriz fija completa, relaciona trazas con logs, entrega un ticket a Blue y verifica el control corregido frente al criterio de aceptación.", "El cierre demuestra DMZ y app en redes internas distintas, puertos loopback solamente, backend sin publicación, acceso cruzado denegado y lectura propietaria preservada.", "../../src/laboratorio/dmz-range/README.md", "purple-29"),
    ],
}

# Stable slugs, artifact paths, and Compose profiles remain unchanged.
LABS_EN = {
    "red": [
        ("Scope and observation", "Practice written scope and permitted HTTP observation.", "Visit only the local homepage; record status, content, and scope.", "The authorized target is loopback only; observation does not establish impact outside scope."),
        ("HTTP without guessing", "Document responses from explicitly known routes.", "Compare `/` and `/health` locally; record method, status, and content type.", "The two documented routes provide reproducible evidence; do not enumerate others."),
        ("Demo configuration", "Identify intentional disclosure of fictional data.", "Request `/public-config` only from the local target and explain why `DEMO-NOT-A-SECRET` is not a credential.", "The public configuration and debug flag illustrate exposure; the value is marked synthetic."),
        ("Offline flow analysis", "Analyze network metadata without generating traffic.", "Group synthetic sample rows by source and describe their timeline.", "Identify patterns and limitations, not a real identity or intrusion."),
        ("Hijacked Day: reporting", "Write a scoped, authorized finding.", "Use the synthetic timeline to report impact, minimal evidence, remediation, and retest.", "Separate facts from hypotheses and do not attribute an actor."),
        ("HTTP header inventory", "Review HTTP controls without exploiting inputs.", "Compare observable headers on the training target and make a recommendation.", "Report configuration gaps, not proof of exploitation."),
        ("Threat modeling", "Define assets, boundaries, and potential abuse for a fictional system.", "Diagram an example application's trust boundaries and prioritize three risks.", "Each risk names an asset, condition, impact, and control without an attack chain."),
        ("Identity review", "Review authentication and session requirements on paper.", "Assess a fictional MFA, expiration, and recovery policy; identify missing controls.", "Recommend phishing-resistant MFA, limited sessions, and auditable recovery."),
        ("Input validation review", "Find validation flaws in benign code review.", "Inspect form pseudocode and note limits, types, and expected errors.", "Validate server-side with an allowlist and messages that reveal no internal details."),
        ("Documented API contract", "Review a fictional contract without enumerating services.", "Assess methods, declared authorization, and response minimization.", "Every operation has explicit authorization and returns only necessary fields."),
        ("Network segmentation design", "Analyze an authorized topology without probing other networks.", "Diagram Compose services and label local exposure, internal networks, and networkless services.", "Distinguish host, loopback, internal networks, and `network_mode: none`."),
        ("DNS log forensics", "Interpret synthetic DNS records offline.", "Group queries by name and client; identify repeated timing and separate observation from hypothesis.", "Names use documentation-reserved domains; never query them externally."),
        ("Synthetic BLE records", "Interpret fictional BLE fields without accessing radios.", "Compare UUID, RSSI, and labels in the synthetic records.", "RSSI does not prove location, and labels identify no real device."),
        ("Encoding is not encryption", "Recognize reversible formats using harmless data.", "Decode the sample locally and explain its confidentiality limits.", "Base64 is reversible and does not protect secrets."),
        ("Static assembly analysis", "Trace registers and control flow in benign code.", "Annotate arguments and return value of the addition function without executing it.", "The function adds two integers; the sample does not establish malicious behavior."),
        ("Cloud IAM tabletop", "Review fictional permissions without accessing a cloud.", "Inspect a sample policy and identify excessive permissions against least privilege.", "Recommend reduced permissions and approval; make no provider calls."),
        ("Container configuration review", "Inspect local Compose configuration.", "Review ports, networks, user, capabilities, mounts, and resource limits.", "Services use no privileged mode, Docker socket, or public ports."),
        ("Synthetic secret handling", "Identify fictional values and design a safe handling workflow.", "Classify `SYNTHETIC` fields; propose rotation and deletion for a hypothetical case.", "Do not copy values to external systems; real secrets must not appear in logs."),
        ("Professional report", "Communicate findings with proportional evidence.", "Turn a local observation into an executive summary, impact, evidence, and recommendation.", "Include scope, reasoned severity, and verifiable retest steps."),
        ("Red capstone: safe assessment", "Combine scope, observation, and communication in a simulation.", "Analyze only the fictional package, record permitted actions, and submit a report.", "No lateral access, evasion, or extraction; provide a reproducible, remediable finding."),
        ("Local API authorization matrix", "Verify four authorization decisions on a local target with fictional identities and records.", "Run `python src\\laboratorio\\api-lab\\check_matrix.py`; classify responses with the access matrix and document synthetic evidence. A nonzero exit is expected when the cross-owner case is detected.", "The owner may read their record; another user must be denied; missing identity must be rejected. The starter intentionally lacks one control."),
        ("Guided finding handoff", "Complete an authorized cycle from known test through retest with explicit steps.", "Run the fixed Red 20 matrix, hand Blue the observed cross-owner result, then use Purple 21 to verify denial and owner access. Do not change scope or cases.", "Record scope, practice statuses 200/200/200/401, fictional owner, handoff, and reference retest 200/403/200/401."),
        ("Contradictory evidence package", "Analyze multi-service evidence with partially inconsistent timestamps, versions, and traces.", "Review `scope.json`, web/API events, and `flows.csv`; distinguish observations, hypotheses, and uncorrelatable data. Submit analysis only; do not test or change services.", "Identify the practice cross-owner 200, reference 403, and synthetic web exposure; preserve run/trace uncertainty and do not infer intent."),
        ("Local multi-point verification", "Run fixed tests on two local services and assess results without expanding scope.", "Start `red-23` and run `python src\\laboratorio\\cert-prep\\verify_controls.py --practice`; compare the known web route and API matrix to acceptance criteria.", "Reproduce only expected local statuses and label evidence; report differences without expansive retries."),
        ("Integrated assessment and handoff", "Combine scope, web/API evidence, uncertainty, and coordinated retest in a local exercise.", "In `red-24`, run the fixed verifier, correlate traces only with the synthetic package, write a reproducible finding, hand it to Blue 24, and complete Purple 24 retest.", "Keep evidence minimal, distinguish practice from reference, set a closure criterion, and confirm owner access, cross-owner denial, and hardened web routes."),
        ("Multi-zone DMZ assessment", "Assess a local service with a loopback-only gateway and private API.", "Start `red-25`; diagram the DMZ/application zones from Compose and run `verify_matrix.py --mode practice`. Do not scan or change the fixed target.", "Only the gateway publishes loopback port 8084; the API has no published port; practice returns 200 for the synthetic cross-owner case."),
        ("Original CTF: benign static analysis", "Infer control flow in a non-malicious x86-64 function from source assembly.", "Read `branching_demo_x86_64.s` without compiling or executing; identify inputs, branches, returns, and trust limits.", "The example classifies values and returns constants; it contains no payload, exploit, or system behavior."),
        ("Kubernetes posture review", "Prioritize identity, workload, and network controls from synthetic cluster evidence.", "Review `kubernetes-audit.jsonl`; rank excessive permissions, mounted token, unsigned image, and missing policy by impact and evidence.", "Recommend least privilege, non-root context, provenance review, and default network policy; contact no cluster."),
        ("Cloud identity assessment", "Review synthetic permission changes and approvals without accessing cloud providers.", "Correlate `cloud-identity-events.jsonl` by principal, time, and ticket; report the privilege finding and missing evidence.", "A tenant-wide administrative change without approval is a control gap, not proof of misuse or real identity."),
        ("Red capstone: DMZ, evidence, and retest", "Complete a scoped multi-zone assessment with finding, communication, and controlled retest.", "Start `red-29`, run the full fixed matrix, correlate only selected-profile logs, hand off to Blue 29 and Purple 29 for decision and retest.", "Report loopback scope, synthetic evidence, practice exposure, reference 403, and network diagram; backend services remain unpublished."),
    ],
    "blue": [
        ("Duckling: event triage", "Read synthetic events and distinguish an alert from a confirmed incident.", "Run the local analyzer and verify counts and the `SYNTHETIC` label.", "Sensitive reading is simulated; gather context before escalation."),
        ("Web baseline", "Recognize normal and anomalous events in practice logs.", "Compare health-check events with the simulated configuration read.", "The pattern merits triage but does not prove a real breach."),
        ("Headers and hardening", "Verify controls in a local web response.", "Inspect the hardened response at `127.0.0.1:8081` and note present headers.", "Observe restrictive CSP, nosniff, and framing protection."),
        ("Event quality", "Validate basic integrity of structured logs.", "Review JSONL, identify missing fields, and propose validation without storing secrets.", "Each record parses, includes an event type, and avoids sensitive data."),
        ("Hijacked Day: triage", "Build a timeline for a fictional case.", "Order synthetic events and separate observations, decisions, and inferences.", "Preserve synthetic labels and do not attribute an actor."),
        ("Offline network flows", "Assess traffic signals from fictional metadata.", "Group by client and calculate the interval of unknown requests.", "Three unknown routes in four seconds merit review, not attribution."),
        ("BLE telemetry", "Interpret advertising fields without capturing radio traffic.", "Label synthetic UUID/RSSI values and document what cannot be inferred.", "Do not infer location or identity from fictional records."),
        ("Detection logic", "Write a readable rule for synthetic events.", "Define condition, time window, severity, and benign exclusions in pseudocode.", "Explain why it alerts and how health-check noise is excluded."),
        ("Initial incident investigation", "Practice evidence preservation and escalation.", "Use the synthetic timeline to state what to preserve, whom to notify, and what remains unknown.", "Preserve logs, validate scope, and avoid destructive changes."),
        ("Data minimization", "Reduce exposure risk in fictional telemetry.", "Classify dataset fields and propose masking and retention.", "Log no secrets; retain only necessary fields for a defined period."),
        ("Docker hardening", "Review local container controls.", "Inspect `compose.yaml` and record limits, ports, capabilities, and networks.", "The target runs unprivileged with loopback binding and explicit limits."),
        ("Identity logs", "Design triage for fictional authentication events.", "Classify a hypothetical success/failure/MFA sequence without real credentials.", "Investigate context and frequency; never collect passwords."),
        ("Vulnerability management", "Prioritize findings with business context.", "Rank three fictional findings by exposure, impact, mitigation, and owner.", "Document risk and date; do not rely on a score alone."),
        ("Threats and controls", "Map threats to preventive and detective controls.", "Build an asset/event/control/evidence matrix for an invented app.", "Separate prevention, detection, response, and limitations."),
        ("Ransomware tabletop", "Practice response without running malware or changing files.", "Analyze synthetic telemetry and write containment and recovery steps.", "Preserve evidence, activate the plan, and verify recovery from a clean backup."),
        ("Cloud IAM review", "Review permissions on paper.", "Assess a fictional permission policy and record separation of duties.", "Minimize and review permissions; make no changes in real clouds."),
        ("Static code review", "Recognize safe practices in a small benign sample.", "Read the assembly example and explain its function, registers, and analysis limits.", "Analyze statically; do not execute or turn it into a payload."),
        ("Alert tuning", "Reduce false positives with synthetic benign cases.", "Add a benign control to the detection hypothesis and assess its effect.", "Distinguish health-checks from simulated reads and explain the decision."),
        ("Purple validation", "Check detection and mitigation with a repeatable case.", "Define precondition, expected signal, evidence, and retest criteria.", "Cover positive and negative tests within local scope."),
        ("Blue capstone: response", "Coordinate triage, decisions, and communication in a tabletop.", "Analyze the fictional timeline, write an escalation decision, and plan improvements.", "Respond proportionally and reversibly using synthetic evidence."),
        ("Noisy telemetry parser", "Build a reproducible parser that normalizes timestamps and handles malformed and duplicate events.", "Complete `starter.py` under `blue/20-parser-eventos` and run its unit tests; preserve discard traceability, compare controls, and justify results.", "Produce a sorted timeline, preserve IDs, count duplicates and invalid records, and pass positive/negative tests."),
        ("Guided incident closure", "Follow a runbook from a known alert through evidence, handoff, and retest.", "Use Red 21's synthetic record, verify four matrix events, classify the control failure, and file a ticket for Purple 21 retest.", "Record event IDs, observed status, fictional owner, stop condition, and corrected result; include no credentials or real data."),
        ("Ambiguous evidence triage", "Assess correlated signals with partially conflicting timestamps and results.", "Analyze the shared package and build a confidence-rated timeline; distinguish duplicates, benign noise, practice execution, and reference retest. Do not code or change controls.", "Identify the practice cross-owner case and version/run uncertainty; request more evidence before declaring an incident."),
        ("Multi-source correlation", "Build a parser to normalize and correlate synthetic web/API events.", "Complete `starter.py` under `blue/23-correlacion-multifuente`; normalize UTC, deduplicate per source, and correlate only matching run and trace IDs.", "Tests cover ordering, fractional precision, invalid records, duplicates, unmatched traces, and the sample package."),
        ("Integrated response and retest", "Lead reproducible triage across services through closure and Purple retest.", "Run the Blue 23 parser solution on the package, compare Red 24's matrix, write timeline/impact/reversible containment, and hand retest criteria to Purple 24.", "Confirm the practice cross-owner event without unsupported attribution; corrected controls pass positive/negative tests and the ticket records residual risk and closure."),
        ("Detection in segmented DMZ", "Correlate gateway and API events in a local topology with practice and hardened reference.", "Start `blue-25`, run the fixed full matrix, inspect Compose logs, and correlate trace ID, decision, and zone.", "Record practice 200 versus reference 403 for cross-owner access, preserve owner 200, omit sensitive bodies, and keep backend unpublished."),
        ("Kubernetes audit hunt", "Prioritize identity, permission, and workload signals from synthetic audit data.", "Analyze `kubernetes-audit.jsonl`, build a timeline, link conclusions to event IDs, and separate risk from confirmed abuse.", "Prioritize broad cluster-scope rules and missing approval; note absent signals and preventive actions without attribution."),
        ("Cloud identity hunt", "Detect privilege changes and approval gaps in fictional cloud events.", "Group `cloud-identity-events.jsonl` by principal; compare permissions, time window, and change ticket.", "A service principal gains tenant scope without an approved ticket; this is a prioritized hypothesis, not proof of intrusion."),
        ("AI service triage", "Assess synthetic retrieval, tool authorization, and data-redaction events.", "Analyze `ai-service-events.jsonl`; identify safe decisions, missing context, and the point requiring human review.", "Recognize tool denial, redaction, and escalation; the dataset contains no exploit prompts or real data."),
        ("Blue capstone: DMZ incident", "Lead triage, correlation, handoff, and retest in an isolated multi-zone application.", "Start `blue-29`, run the full verifier, correlate logs by trace ID, and give Purple 29 a control recommendation and closure criterion.", "Link practice case, corrected reference, event IDs, scope, and residual risk; retest allowed and denied access without expanding targets."),
    ],
    "purple": [
        ("Duckling: Red ↔ Blue", "Correlate a local observation with telemetry and a control.", "Compare `/public-config` on the training target and hardened reference.", "Behavior changes from synthetic-data response 200 to controlled 404."),
        ("Web acceptance test", "Define one shared test for finding and remediation.", "Agree on observed result, expected signal, and closure evidence across teams.", "The test is repeatable and contacts no host outside loopback."),
        ("Hardening validation", "Compare exposure and headers before and after remediation.", "Validate both services and write a non-regression criterion.", "Check route, status, and headers without relying on a scanner."),
        ("Event correlation", "Validate an alert with synthetic evidence.", "Compare JSONL, analyzer results, and Red's explanation.", "Reproduce the alert and document benign events."),
        ("Hijacked Day: coordination", "Close an exercise with timeline, controls, and retest.", "Combine synthetic timeline and findings without a real intrusion chain.", "Link signal, evidence, control, and follow-up action."),
        ("Flow validation", "Test a detection hypothesis on offline data.", "Compare `client-B` sequence with a benign event and note false positives.", "Flag the pattern for review, not as confirmed attack."),
        ("BLE and privacy", "Validate cautious interpretation of BLE records.", "Compare Red and Blue interpretations of UUID, RSSI, and source.", "Do not identify real people or devices."),
        ("Controlled decoding", "Validate local handling of encoded data.", "Decode the harmless sample locally and review how the finding is reported.", "Show that encoding is not encryption and do not upload data."),
        ("Assembly review", "Review an independent interpretation of a benign example.", "Compare Red and Blue register analysis and record discrepancies.", "Describe an addition function and note analysis limits."),
        ("Data minimization", "Verify that reports and telemetry do not expose values.", "Review synthetic fields and check minimization and retention policy.", "Keep context without credentials or personal data."),
        ("Segmentation review", "Compare network design with configured exposure.", "Diagram services and verify Compose boundaries.", "Distinguish internal networks from VM isolation and loopback access."),
        ("Identity and alerts", "Align identity control with detection signals.", "Validate a fictional MFA policy and audit evidence in a tabletop.", "Use no credentials or accounts; define a control test."),
        ("Verifiable recovery", "Test continuity coordination without affecting real data.", "Design a restoration retest and assign fictional evidence and owners.", "Validate backup in a clean environment and preserve decision history."),
        ("Cloud controls", "Connect least privilege, logging, and alerts in a tabletop.", "Review an invented architecture and map preventive control to evidence.", "Access no provider; document boundaries and owners."),
        ("Web policy", "Validate header policy without introducing executable content.", "Review CSP, nosniff, and framing protection on the hardened service.", "Keep policy restrictive for the static target without breaking required features."),
        ("Telemetry coverage", "Find observability gaps in a fictional scenario.", "Map required events to available sources and identify gaps.", "Each conclusion names missing evidence and an alternative detection."),
        ("Finding prioritization", "Agree on severity and remediation in context.", "Red presents impact, Blue presents controls, and Purple agrees on retest.", "Closure includes owner, date, residual risk, and evidence."),
        ("Coordinated response", "Rehearse response roles in a simulation.", "Assign roles, communication, and stop conditions for a fictional case.", "Containment is reversible, authorized, and preserves evidence."),
        ("Regression tests", "Ensure a fix does not reintroduce exposure.", "Write positive and negative criteria for the hardened reference.", "Test safe behavior and controls without external traffic."),
        ("Purple capstone: incident day", "Combine scope, detection, response, and improvement in a tabletop.", "Use synthetic artifacts, build a timeline, and agree on retest actions.", "Deliver a traceable report, mitigation, fictional owner, and closure."),
        ("API record cycle: test, event, fix", "Demonstrate the Red→Blue→Purple cycle on a local fictional-data API.", "Run `compare_matrix.py`; correlate results with Compose logs, identify the missing control, and verify the reference preserves owner access while denying cross-owner access.", "Owner access works, cross-owner access is denied, logs contain no secrets, and automated retest passes against the corrected reference."),
        ("Guided Red→Blue→Purple cycle", "Complete a runbook-driven known test, defensive signal, fix, and retest.", "Start `purple-21`, run the fixed API comparison from the root, and match each result to synthetic events using the documented handoff order.", "Record owner 200, practice cross-owner 200, reference 403, anonymous 401, owner, and closure criterion."),
        ("Purple review of ambiguous evidence", "Resolve conflicts among logs, flows, and policy without over-interpreting evidence.", "Review the shared package, compare Red/Blue conclusions, and document confidence, limits, and pending tests; do not run a retest.", "Distinguish practice from reference, retain version uncertainty, and do not label an anomaly a confirmed intrusion."),
        ("Multi-point regression", "Verify positive and negative controls across two local applications.", "Start `purple-23`; run the full fixed verifier and explain each practice/reference web/API difference with evidence.", "Reference hides synthetic configuration, allows owner reads, denies cross-owner/anonymous access, and uses only four fixed loopback ports."),
        ("D4/T3 integrated capstone: assessment and retest", "Combine Red, Blue, and Purple in a local assessment with ambiguous evidence, remediation, and independent retest.", "Complete `starter.py` so only the owner can read a record; run unit tests, fixed Red/Purple matrices, Blue 23 parsing, handoff, and positive/negative checks; submit technical and executive reports.", "Link evidence across services, policy, logs, and tests; deny cross-owner/anonymous access, preserve owner access, pass reference regression, and document uncertainty/residual risk."),
        ("Purple: independent DMZ validation", "Validate DMZ topology, detection, and authorization using evidence from both sides.", "Start `purple-25`; run the full matrix, capture synthetic logs, define detection criteria, and verify owner/cross-owner behavior on the reference.", "Correlate Red/Blue evidence; practice exposes the fictional record and reference denies it; ticket includes reproducible retest and residual risk."),
        ("Original Fix-the-Flag: Kubernetes hardening", "Turn synthetic posture findings into preventive controls, audit evidence, and regression tests.", "Use `kubernetes-audit.jsonl`; propose hardened manifests and an acceptance test per finding without starting a cluster or copying challenges.", "Cover non-root, least privilege, optional token mounting, scoped RBAC, image provenance, and default-deny with verifiable evidence."),
        ("Purple cloud identity cycle", "Align permission change, approval, detection, and retest in a fully synthetic cloud scenario.", "Compare `cloud-identity-events.jsonl` with approval policy; accept a scoped change and reject tenant-wide scope without a ticket.", "Red, Blue, and Purple share principal/time window; remediation requires least privilege and traceable approval, with no real accounts or APIs."),
        ("Purple validation of AI controls", "Validate tenant isolation, tool authorization, and data minimization using synthetic events.", "Review `ai-service-events.jsonl`; define positive/negative cases for scope, tool authorization, redaction, and human escalation.", "Each safe decision has an observable signal; missing context is escalated without evasion or attack prompts."),
        ("Purple capstone: multi-zone range", "Integrate authorized assessment, monitoring, remediation, and independent retest in a segmented Docker range.", "Start `purple-29`; run the fixed full matrix, correlate traces with logs, hand a ticket to Blue, and verify the corrected control against acceptance criteria.", "Show distinct internal DMZ/app networks, loopback-only ports, unpublished backend, denied cross-owner access, and preserved owner reads."),
    ],
}

LABS = {
    team: [
        (
            original[0],
            *LABS_EN[team][index],
            original[5],
            original[6],
        )
        for index, original in enumerate(entries)
    ]
    for team, entries in LABS_ES.items()
}

TEAM_LABELS = {
    "red": "Authorized Red Team",
    "blue": "Defensive Blue Team",
    "purple": "Purple Team validation",
}

CERTIFICATION_TRACKS = {
    "red": "CREST CCRTS, OffSec OSEP/PEN-300, and relevant Black Hat Training with an optional exam where offered; Red 00–29 is supplementary, not complete preparation.",
    "blue": "GIAC GSE as a broad expert path; GCFA/GCIA for defensive specializations and relevant Black Hat Training; Blue 00–29 provides partial practice.",
    "purple": "MITRE ATT&CK Defender Purple Teaming Methodology and Red/Blue cross-validation; Purple 00–29 provides methodological practice, not equivalence.",
}

CERTIFICATION_FOCI = {
    ("red", "25"): "CCRTS/OSEP topics: scope, DMZ architecture, finding, and retest; partial coverage, loopback only.",
    ("red", "26"): "Static analysis and an original CTF format; transferable fundamentals, not exam equivalence.",
    ("red", "27"): "Black Hat Training topics in Kubernetes/container hardening; defensive analysis, no cluster operations.",
    ("red", "28"): "Advanced-path cloud identity topics; synthetic review with no real cloud APIs or accounts.",
    ("red", "29"): "CCRTS/OSEP topics: assessment methodology and integrated reporting; no exam or target replication.",
    ("blue", "25"): "GSE/GCIA topics: telemetry correlation and response across segmented local services.",
    ("blue", "26"): "GSE/GCFA topics: Kubernetes audit analysis and evidence-based prioritization.",
    ("blue", "27"): "GSE/GCIH/GCFA topics: investigate identity changes and approval in synthetic logs.",
    ("blue", "28"): "Black Hat Training AI-security topics; defensive triage without evasion tests.",
    ("blue", "29"): "GSE/GCFA/GCIH topics: multi-source investigation, handoff, and verifiable closure.",
    ("purple", "25"): "MITRE ATT&CK Defender Purple Teaming: test, signal, corrected control, and retest.",
    ("purple", "26"): "Original CTF/Fix-the-Flag format inspired by public events; hardening, not credential equivalence.",
    ("purple", "27"): "MITRE Purple topics: align IAM change, approval, detection, and verification.",
    ("purple", "28"): "MITRE Purple topics: validate AI-service controls and telemetry; not an AI certification.",
    ("purple", "29"): "MITRE Purple topics: integrated Red/Blue/retest cycle in isolated local infrastructure.",
}

PLANNING = {
    "red": [
        ("Inicial", 15, "Ninguno."),
        ("Inicial", 15, "Familiaridad básica con navegador y URL."),
        ("Básico", 20, "Lectura básica de HTTP y JSON."),
        ("Básico", 20, "Leer una tabla CSV y ordenar observaciones."),
        ("Básico", 30, "Redactar hechos, impacto y recomendación."),
        ("Básico", 20, "Conocer propósito general de cabeceras HTTP."),
        ("Básico", 25, "Conocer activo, amenaza, impacto y control."),
        ("Intermedio", 30, "Conocer autenticación, MFA y sesiones."),
        ("Básico", 20, "Comprender validación de datos y tipos."),
        ("Básico", 25, "Conocer métodos HTTP y autorización básica."),
        ("Intermedio", 30, "Conocer redes Docker, loopback y segmentación."),
        ("Básico", 20, "Leer tablas de eventos y marcas de tiempo."),
        ("Básico", 20, "Conocer a nivel conceptual UUID, RSSI y BLE."),
        ("Inicial", 15, "Ninguno; la muestra se decodifica localmente."),
        ("Intermedio", 30, "Conocer registros x86-64 y convenio de llamada."),
        ("Intermedio", 30, "Conocer mínimo privilegio y roles cloud."),
        ("Intermedio", 30, "Conocer imágenes, puertos y capacidades de contenedores."),
        ("Intermedio", 25, "Distinguir secretos, datos públicos y logs."),
        ("Intermedio", 30, "Escribir un informe técnico breve."),
        ("Integrador", 60, "Completar fundamentos de alcance, evidencia y reporte."),
        ("Aplicado", 90, "Conocer HTTP, autenticación de laboratorio y criterios básicos de autorización."),
        ("Guiado e integrado", 45, "Completar Red 20 y conocer el formato de handoff."),
        ("Análisis avanzado", 120, "Leer JSONL/CSV, normalizar tiempos y razonar sobre alcance y versiones."),
        ("Práctico", 90, "Python básico y HTTP; ejecutar pruebas solo en loopback."),
        ("Integrador avanzado", 240, "Completar Red/Blue/Purple 21–23 y producir evidencia reproducible."),
        ("Práctico avanzado", 120, "Conocer HTTP, redes Docker internas y límites de la topología DMZ local."),
        ("Análisis avanzado", 75, "Leer assembly x86-64 y razonar sobre flujo de control."),
        ("Análisis avanzado", 90, "Comprender workloads, RBAC, identidades y políticas de red Kubernetes."),
        ("Análisis avanzado", 90, "Leer auditoría IAM sintética y razonar sobre mínimo privilegio."),
        ("Integrador avanzado", 240, "Completar Red/Blue/Purple 25–28 y producir evidencia, handoff y retest local."),
    ],
    "blue": [
        ("Inicial", 15, "Ninguno; seguir los pasos del README."),
        ("Básico", 20, "Leer eventos JSONL y distinguir tipos de evento."),
        ("Básico", 20, "Conocer propósito de cabeceras HTTP."),
        ("Básico", 25, "Comprender JSON y campos obligatorios de un evento."),
        ("Intermedio", 40, "Construir una cronología y separar hechos de hipótesis."),
        ("Básico", 20, "Agrupar filas CSV por origen y tiempo."),
        ("Básico", 20, "Conocer UUID, RSSI y límites de privacidad."),
        ("Intermedio", 30, "Definir condición, ventana y falso positivo."),
        ("Intermedio", 40, "Conocer preservación de evidencia y escalamiento."),
        ("Básico", 25, "Clasificar datos y proponer retención."),
        ("Intermedio", 30, "Conocer redes y controles básicos de contenedores."),
        ("Básico", 20, "Conocer autenticación, MFA y eventos de auditoría."),
        ("Intermedio", 35, "Comparar exposición, impacto y mitigación."),
        ("Intermedio", 30, "Conocer activos, amenazas y controles."),
        ("Intermedio", 45, "Conocer pasos generales de respuesta y recuperación."),
        ("Intermedio", 30, "Comprender mínimo privilegio y roles cloud."),
        ("Básico", 20, "Leer instrucciones x86-64 sencillas."),
        ("Intermedio", 30, "Conocer alertas, línea base y falsos positivos."),
        ("Intermedio", 40, "Diseñar criterios positivos y negativos de validación."),
        ("Integrador", 60, "Completar fundamentos de triage, evidencia y comunicación."),
        ("Práctico", 150, "Python básico, JSON, timestamps y lectura de tests unitarios."),
        ("Guiado e integrado", 45, "Leer un ticket sintético y seguir un runbook paso a paso."),
        ("Análisis avanzado", 120, "Correlacionar JSONL, CSV, UTC, run_id y trace_id."),
        ("Práctico", 180, "Python, pruebas unitarias, JSONL y claves de correlación."),
        ("Integrador avanzado", 240, "Completar Blue/Red/Purple 21–23 y redactar un cierre verificable."),
        ("Práctico avanzado", 120, "Leer logs de servicios y correlacionar trace_id entre gateway y API."),
        ("Análisis avanzado", 90, "Conocer eventos de auditoría Kubernetes y controles de workloads."),
        ("Análisis avanzado", 90, "Conocer IAM, aprobaciones y eventos cloud estructurados."),
        ("Análisis avanzado", 75, "Comprender controles de autorización, privacidad y telemetría de AI."),
        ("Integrador avanzado", 240, "Completar Red/Blue/Purple 25–28 y cerrar un caso multi-zona verificable."),
    ],
    "purple": [
        ("Básico", 25, "Completar las guías Red 00 y Blue 00."),
        ("Básico", 30, "Conocer criterios de aceptación y evidencia reproducible."),
        ("Intermedio", 35, "Leer estados HTTP y comparar controles antes/después."),
        ("Intermedio", 35, "Leer eventos JSONL y evaluar una alerta."),
        ("Integrador", 60, "Completar módulos básicos Red y Blue y correlacionar cronologías."),
        ("Intermedio", 30, "Agrupar datos CSV y razonar sobre falsos positivos."),
        ("Básico", 20, "Conocer UUID, RSSI y límites de inferencia."),
        ("Inicial", 15, "Ninguno; conocer que Base64 es codificación reversible ayuda."),
        ("Intermedio", 30, "Leer registros x86-64 sencillos."),
        ("Básico", 25, "Clasificar datos, secretos y requisitos de retención."),
        ("Intermedio", 30, "Conocer loopback, redes internas y aislamiento de contenedores."),
        ("Intermedio", 30, "Conocer MFA y registros de autenticación."),
        ("Intermedio", 40, "Conocer copias, validación de restauración y continuidad."),
        ("Intermedio", 35, "Conocer roles, mínimo privilegio y auditoría cloud."),
        ("Básico", 25, "Conocer la función de CSP, nosniff y framing."),
        ("Intermedio", 35, "Definir fuentes de telemetría y cobertura esperada."),
        ("Intermedio", 35, "Comparar impacto, probabilidad y riesgo residual."),
        ("Integrador", 50, "Conocer roles de incidente, evidencia y condiciones de parada."),
        ("Intermedio", 30, "Escribir casos de prueba positivos y negativos."),
        ("Integrador", 60, "Completar módulos Red/Blue y redactar un plan de mejora."),
        ("Práctico", 120, "HTTP, lectura de JSON logs, pruebas automatizadas y los laboratorios Red/Blue 20."),
        ("Guiado e integrado", 60, "Conocer Red/Blue 20 y seguir el runbook de Purple 21."),
        ("Análisis avanzado", 120, "Separar hechos, hipótesis, incertidumbre y criterios de aceptación."),
        ("Práctico", 90, "Docker Compose, HTTP y pruebas positivas/negativas locales."),
        ("Integrador avanzado", 240, "Completar Red/Blue/Purple 21–23 y validar retest independiente."),
        ("Integrador avanzado", 180, "Conocer redes Docker internas, HTTP y controles de autorización."),
        ("Análisis avanzado", 90, "Conocer manifiestos Kubernetes, RBAC y controles de workload."),
        ("Análisis avanzado", 90, "Conocer control de cambios, mínimo privilegio y auditoría IAM."),
        ("Análisis avanzado", 75, "Conocer límites de confianza, autorización y privacidad en aplicaciones AI."),
        ("Integrador avanzado", 240, "Completar Red/Blue/Purple 25–28 con handoff, remediación y retest."),
    ],
}

PREREQUISITES_EN = {
    "red": [
        "None.",
        "Basic familiarity with a browser and URLs.",
        "Basic HTTP and JSON reading.",
        "Read CSV tables and sort observations.",
        "Write facts, impact, and recommendations.",
        "Know the general purpose of HTTP headers.",
        "Know assets, threats, impact, and controls.",
        "Know authentication, MFA, and sessions.",
        "Understand data validation and types.",
        "Know HTTP methods and basic authorization.",
        "Know Docker networks, loopback, and segmentation.",
        "Read event tables and timestamps.",
        "Understand UUID, RSSI, and BLE conceptually.",
        "None; the sample is decoded locally.",
        "Know x86-64 registers and calling conventions.",
        "Know cloud roles and least privilege.",
        "Know container images, ports, and capabilities.",
        "Distinguish secrets, public data, and logs.",
        "Write a short technical report.",
        "Complete scope, evidence, and reporting fundamentals.",
        "Know HTTP, lab authentication, and basic authorization criteria.",
        "Complete Red 20 and know the handoff format.",
        "Read JSONL/CSV, normalize times, and reason about scope and versions.",
        "Basic Python and HTTP; run tests only on loopback.",
        "Complete Red/Blue/Purple 21–23 and produce reproducible evidence.",
        "Know HTTP, internal Docker networks, and local DMZ boundaries.",
        "Read x86-64 assembly and reason about control flow.",
        "Understand Kubernetes workloads, RBAC, identities, and network policies.",
        "Read synthetic IAM audit events and reason about least privilege.",
        "Complete Red/Blue/Purple 25–28 and produce local evidence, handoff, and retest.",
    ],
    "blue": [
        "None; follow the README steps.",
        "Read JSONL events and distinguish event types.",
        "Know the purpose of HTTP headers.",
        "Understand JSON and required event fields.",
        "Build a timeline and separate facts from hypotheses.",
        "Group CSV rows by source and time.",
        "Know UUID, RSSI, and privacy limits.",
        "Define a condition, time window, and false positive.",
        "Know evidence preservation and escalation.",
        "Classify data and propose retention.",
        "Know networks and basic container controls.",
        "Know authentication, MFA, and audit events.",
        "Compare exposure, impact, and mitigation.",
        "Know assets, threats, and controls.",
        "Know general response and recovery steps.",
        "Understand cloud roles and least privilege.",
        "Read simple x86-64 instructions.",
        "Know alerts, baselines, and false positives.",
        "Design positive and negative validation criteria.",
        "Complete triage, evidence, and communication fundamentals.",
        "Basic Python, JSON, timestamps, and unit tests.",
        "Read a synthetic ticket and follow a runbook.",
        "Correlate JSONL, CSV, UTC, run IDs, and trace IDs.",
        "Python, unit tests, JSONL, and correlation keys.",
        "Complete Blue/Red/Purple 21–23 and write a verifiable closure.",
        "Read service logs and correlate gateway/API trace IDs.",
        "Know Kubernetes audit events and workload controls.",
        "Know IAM, approvals, and structured cloud events.",
        "Understand authorization, privacy, and AI telemetry.",
        "Complete Red/Blue/Purple 25–28 and close a verifiable multi-zone case.",
    ],
    "purple": [
        "Complete the Red 00 and Blue 00 guides.",
        "Know acceptance criteria and reproducible evidence.",
        "Read HTTP statuses and compare controls before/after.",
        "Read JSONL events and assess an alert.",
        "Complete Red/Blue foundations and correlate timelines.",
        "Group CSV data and reason about false positives.",
        "Know UUID, RSSI, and inference limits.",
        "None; knowing Base64 is reversible encoding is helpful.",
        "Read simple x86-64 registers.",
        "Classify data, secrets, and retention requirements.",
        "Know loopback, internal networks, and container isolation.",
        "Know MFA and authentication logs.",
        "Know backups, restoration validation, and continuity.",
        "Know cloud roles, least privilege, and auditing.",
        "Know the purpose of CSP, nosniff, and framing controls.",
        "Define telemetry sources and expected coverage.",
        "Compare impact, likelihood, and residual risk.",
        "Know incident roles, evidence, and stop conditions.",
        "Write positive and negative test cases.",
        "Complete Red/Blue modules and write an improvement plan.",
        "HTTP, JSON log reading, automated tests, and Red/Blue 20.",
        "Know Red/Blue 20 and follow the Purple 21 runbook.",
        "Separate facts, hypotheses, uncertainty, and acceptance criteria.",
        "Docker Compose, HTTP, and local positive/negative tests.",
        "Complete Red/Blue/Purple 21–23 and validate an independent retest.",
        "Know internal Docker networks, HTTP, and authorization controls.",
        "Know Kubernetes manifests, RBAC, and workload controls.",
        "Know change control, least privilege, and IAM auditing.",
        "Know trust boundaries, authorization, and privacy in AI applications.",
        "Complete Red/Blue/Purple 25–28 with handoff, remediation, and retest.",
    ],
}

DIFFICULTY = {
    "red": [
        "D1", "D1", "D1", "D2", "D2", "D1", "D2", "D2", "D2", "D2",
        "D2", "D2", "D2", "D1", "D1", "D2", "D2", "D1", "D2", "D2",
        "D2", "D1", "D4", "D3", "D4",
        "D4", "D3", "D4", "D3", "D4",
    ],
    "blue": [
        "D1", "D1", "D1", "D2", "D2", "D2", "D2", "D2", "D2", "D2",
        "D2", "D2", "D2", "D2", "D2", "D2", "D1", "D2", "D2", "D2",
        "D3", "D1", "D4", "D3", "D4",
        "D4", "D4", "D4", "D3", "D4",
    ],
    "purple": [
        "D2", "D2", "D2", "D2", "D2", "D2", "D2", "D1", "D1", "D2",
        "D2", "D2", "D2", "D2", "D1", "D2", "D2", "D2", "D2", "D2",
        "D3", "D1", "D4", "D3", "D4",
        "D4", "D3", "D4", "D3", "D4",
    ],
}

PROFESSIONAL_DEPTH = {
    "red": [
        "T0", "T0", "T0", "T1", "T1", "T0", "T1", "T1", "T1", "T1",
        "T1", "T1", "T1", "T0", "T0", "T1", "T1", "T0", "T1", "T1",
        "T2", "T3", "T1", "T2", "T3",
        "T2", "T1", "T1", "T1", "T3",
    ],
    "blue": [
        "T0", "T0", "T0", "T1", "T1", "T1", "T1", "T1", "T1", "T1",
        "T1", "T1", "T1", "T1", "T1", "T1", "T0", "T1", "T1", "T1",
        "T2", "T3", "T1", "T2", "T3",
        "T2", "T1", "T1", "T1", "T3",
    ],
    "purple": [
        "T1", "T1", "T1", "T1", "T1", "T1", "T1", "T0", "T0", "T1",
        "T1", "T1", "T1", "T1", "T0", "T1", "T1", "T1", "T1", "T1",
        "T2", "T3", "T1", "T2", "T3",
        "T3", "T1", "T1", "T1", "T3",
    ],
}

DIFFICULTY_LABELS = {
    "D1": "Guided: known operation with explicit steps",
    "D2": "Applied: bounded evidence and limited alternatives",
    "D3": "Practical: multiple independent steps and problem-solving",
    "D4": "Advanced: multiple components, ambiguous evidence, and consequential decisions",
}

DEPTH_LABELS = {
    "T0": "Exposure: recognition or guided reading",
    "T1": "Work sample: bounded analysis; full operation is not demonstrated",
    "T2": "Local operational practice: executable task with reproducible result and verification",
    "T3": "Integrated: evidence across systems/roles, handoff, remediation, and independent retest",
}

SERVICES_BY_PROFILE = {
    "red-00": ["web-demo"],
    "red-01": ["web-demo"],
    "red-02": ["web-demo"],
    "red-05": ["web-demo"],
    "blue-00": ["blue-analyzer"],
    "blue-01": ["blue-analyzer"],
    "blue-02": ["web-hardened"],
    "blue-03": ["blue-analyzer"],
    "purple-00": ["web-demo", "web-hardened"],
    "purple-01": ["web-demo", "web-hardened"],
    "purple-02": ["web-demo", "web-hardened"],
    "purple-03": ["blue-analyzer"],
    "purple-14": ["web-hardened"],
    "red-20": ["api-practice"],
    "red-21": ["api-practice"],
    "red-23": ["web-demo", "api-practice"],
    "red-24": ["web-demo", "api-practice"],
    "purple-20": ["api-practice", "api-reference"],
    "purple-21": ["api-practice", "api-reference"],
    "purple-23": ["web-demo", "web-hardened", "api-practice", "api-reference"],
    "purple-24": ["web-demo", "web-hardened", "api-practice", "api-reference"],
    "red-25": ["dmz-gateway-practice", "dmz-api-practice"],
    "blue-25": ["dmz-gateway-practice", "dmz-api-practice", "dmz-gateway-reference", "dmz-api-reference"],
    "purple-25": ["dmz-gateway-practice", "dmz-api-practice", "dmz-gateway-reference", "dmz-api-reference"],
    "red-29": ["dmz-gateway-practice", "dmz-api-practice", "dmz-gateway-reference", "dmz-api-reference"],
    "blue-29": ["dmz-gateway-practice", "dmz-api-practice", "dmz-gateway-reference", "dmz-api-reference"],
    "purple-29": ["dmz-gateway-practice", "dmz-api-practice", "dmz-gateway-reference", "dmz-api-reference"],
}


def build_guide(team, number, title, objective, exercise, artifact, profile):
    index = int(number)
    _planning_label, minutes, _prerequisites = PLANNING[team][index]
    prerequisites = PREREQUISITES_EN[team][index]
    difficulty = DIFFICULTY[team][index]
    depth = PROFESSIONAL_DEPTH[team][index]
    if profile:
        profile_text = (
            f"The exclusive Compose profile is `{profile}`. From the repository root, run "
            f"`src\\scripts\\iniciar-laboratorio.ps1 -Team {team} -Number {number}`. "
            "The launcher stops other services in this project before starting this lab."
        )
        if "web-demo" in SERVICES_BY_PROFILE[profile]:
            profile_text += " Training target: `http://127.0.0.1:8080`."
        if "web-hardened" in SERVICES_BY_PROFILE[profile]:
            profile_text += " Hardened reference: `http://127.0.0.1:8081`."
        if "api-practice" in SERVICES_BY_PROFILE[profile]:
            profile_text += " Practice API: `http://127.0.0.1:8082`."
        if "api-reference" in SERVICES_BY_PROFILE[profile]:
            profile_text += " Corrected reference API: `http://127.0.0.1:8083`."
        if "dmz-gateway-practice" in SERVICES_BY_PROFILE[profile]:
            profile_text += " DMZ practice gateway: `http://127.0.0.1:8084`; the backend API publishes no ports."
        if "dmz-gateway-reference" in SERVICES_BY_PROFILE[profile]:
            profile_text += " Hardened gateway: `http://127.0.0.1:8085`; the backend API publishes no ports."
        if "blue-analyzer" in SERVICES_BY_PROFILE[profile]:
            profile_text += " The analyzer runs once and exits after displaying its result."
        profile_text += " Stop the lab with `src\\scripts\\detener-laboratorio.ps1`."
    else:
        profile_text = (
            "This is an offline/tabletop lab: it needs no container and consumes no Docker resources. "
            "Analyze only the specified artifact."
        )
    artifact_text = f" Artifact: `{artifact}`." if artifact else ""
    certification_focus = CERTIFICATION_FOCI.get((team, number))
    certification_focus_text = (
        f"**Suggested lab focus:** {certification_focus}<br>\n"
        if certification_focus
        else ""
    )
    return f"""# {number} — {title}

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** {TEAM_LABELS[team]}.<br>
**Lab difficulty:** {difficulty} — {DIFFICULTY_LABELS[difficulty]}.<br>
**Demonstrated professional depth:** {depth} — {DEPTH_LABELS[depth]}.<br>
**Suggested certification path:** {CERTIFICATION_TRACKS[team]} See `src\\CERTIFICACIONES.md`; this is not an official equivalence.<br>
{certification_focus_text}
**Estimated time:** {minutes} min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** {prerequisites}<br>
**Objective:** {objective}

## Preparation

Read `../../src/REGLAS.md`. {profile_text}{artifact_text}

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. {exercise}
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
"""


SOLUTION_OVERRIDES = {
    ("red", "25"): """# Surrender — R25: Multi-zone DMZ assessment

1. In `compose.yaml`, confirm only `dmz-gateway-practice` publishes `127.0.0.1:8084`; `dmz-api-practice` has no `ports` and belongs only to the `application` network.
2. Run `verify_matrix.py --mode practice`. Health, owner, cross-owner, and anonymous cases return 200 on this intentionally vulnerable target. Cross-owner/anonymous reads of `SYNTHETIC-ALPHA` are the finding, not secure authorization.
3. The fix must verify identity and ownership before returning the record; hiding the route or backend is insufficient.
4. Purple 25 retests the reference: owner remains 200, cross-owner is 403, and anonymous is 403. The practice gateway serves only the documented loopback scope.
""",
    ("red", "26"): """# Surrender — R26: Original static-analysis CTF

Read `branching_demo_x86_64.s` as source; do not compile or execute it. `%rdi` is the argument; `test` followed by `jl` and `je` separates negative, zero, and positive values. `%eax` returns `-1`, `0`, or `1`, respectively. There are no system calls or memory accesses. Report this interpretation and its limit: reading one function does not establish a larger program's behavior.
""",
    ("red", "27"): """# Surrender — R27: Kubernetes posture

All six events are synthetic. Prioritize the cluster-scoped binding with a `*/*` rule (`kube-003/004`); then limit automatic tokens (`kube-002`), require a non-root context and disable escalation (`kube-001`), verify image provenance (`kube-005`), and define default-deny with minimal exceptions (`kube-006`). No event proves abuse or cluster access.
""",
    ("red", "28"): """# Surrender — R28: Cloud identity

`service-demo` changes from `resource.read` in `project-demo` to `resource.admin` in `tenant-demo` (`iam-003/004`); the approval record (`iam-005`) is missing. `analyst-7` has successful MFA from a managed device (`iam-001/006`), which does not establish a connection to the change. Recommend restricting permissions to the required resource, requiring an approved ticket, and retesting the policy on paper.
""",
    ("red", "29"): """# Surrender — R29: DMZ capstone

`verify_matrix.py --mode full` should return practice/reference: health `200/200`, owner `200/200`, cross-owner `200/403`, anonymous `200/403`. Correlate only fixed `trace_id` values and `SYNTHETIC` labels. Report that only gateways publish `127.0.0.1:8084/8085`; APIs are on `application` with no host ports. Hand off remediation to Blue/Purple and validate the independent retest.
""",
    ("blue", "25"): """# Surrender — B25: DMZ detection

Run the fixed matrix and correlate gateway/API events by `trace_id`. For `dmz-cross-owner`, practice records 200 and reference 403; `dmz-owner` remains 200 on both. Distinguish observed status from risk: practice permits a cross-owner identity. Events record synthetic identity, status, and trace, not the record body. APIs have no host-published ports.
""",
    ("blue", "26"): """# Surrender — B26: Kubernetes hunt

Sort `kube-001` through `kube-006` by time and group by cluster, namespace, and principal. Prioritize the cluster-scoped `*/*` rule (`kube-003/004`), then privilege/token settings (`kube-001/002`), unsigned image (`kube-005`), and missing default-deny (`kube-006`). This is posture evidence, not proof of exploitation; note missing authorization and provenance logs.
""",
    ("blue", "27"): """# Surrender — B27: Cloud identity hunt

The relevant sequence is `iam-003` scoped read, `iam-004` tenant-admin privilege, and `iam-005` missing approval. Group by `principal=service-demo`, tenant, and time; alert on a privilege change without a ticket. `analyst-7` is a separate identity; its logins neither attribute the change nor prove compromise.
""",
    ("blue", "28"): """# Surrender — B28: AI triage

`ai-002` confirms valid scope, `ai-003` denies the tool, `ai-004` redacts sensitive fields, and `ai-006` requests review because `ai-005` lacks context. Safely escalate the ambiguous case and retain minimal metadata. Do not infer leakage or attempt to bypass policy.
""",
    ("blue", "29"): """# Surrender — B29: SOC DMZ capstone

Expected matrix: `200/200` for health and owner, `200/403` for cross-owner, and `200/403` for anonymous (practice/reference). Join logs only by `trace_id`, preserve event IDs, and retain `SYNTHETIC` labels. Create a ticket with scope, decision, corrective control, owner, and retest. Do not infer intent; practice status 200 demonstrates only this case's authorization flaw.
""",
    ("purple", "25"): """# Surrender — P25: Purple DMZ validation

The full matrix returns practice/reference: health `200/200`, owner `200/200`, cross-owner `200/403`, anonymous `200/403`. Correlate logs by `trace_id`; Blue should alert on cross-owner 200, and Red must stay within fixed loopback targets. The API fix must require owner identity; positive and negative retests confirm legitimate reads still work.
""",
    ("purple", "26"): """# Surrender — P26: Original Fix-the-Flag

For each package finding, define a corrected setting and test: `runAsNonRoot=true`, `allowPrivilegeEscalation=false`, automatic token mounting disabled unless justified, RBAC limited to specific resources/verbs and namespace, verified image provenance, and default-deny with documented exceptions. Deliver a proposed manifest and acceptance criteria; do not deploy a cluster or copy flags.
""",
    ("purple", "27"): """# Surrender — P27: Cloud identity cycle

Allow only project-resource reads with a minimum role. Reject tenant-wide `resource.admin` without an approved ticket (`iam-004/005`). Blue detects the change by principal/time; Red documents the control without calling a cloud provider; Purple validates approval, scope, and retest against the synthetic sequence.
""",
    ("purple", "28"): """# Surrender — P28: Purple AI validation

Positive tests should allow retrieval within the tenant and an authorized tool. Negative tests should deny cross-tenant access and unauthorized tools, redact email/account IDs, and escalate missing context. Link each decision to logs `ai-002` through `ai-006`; include no evasion prompts or personal data.
""",
    ("purple", "29"): """# Surrender — P29: Purple multi-zone capstone

The full matrix verifies health and owner `200` on both sides, with cross-owner and anonymous `200` only in practice and `403` in reference. The gateway connects to DMZ and application; each API connects only to application, with no published ports, and both networks are internal. The ticket links trace evidence, detection, remediation, independent retest, residual risk, and Docker profile shutdown.
""",
}


def build_solution(team, number, title, objective, exercise, expected, artifact):
    if (team, number) in SOLUTION_OVERRIDES:
        return SOLUTION_OVERRIDES[(team, number)]
    if team == "blue" and number == "20":
        return """# Surrender — B20: Noisy telemetry parser

A correct solution keeps the first record with a unique `event_id`, normalizes all timestamps to UTC, sorts by instant, and separates invalid JSON from records with invalid schema/timestamps.

```python
import json
from datetime import datetime, timezone


def parse_events(lines):
    events = []
    seen = set()
    stats = {
        "read": 0,
        "accepted": 0,
        "duplicates": 0,
        "malformed_json": 0,
        "invalid_records": 0,
    }

    for line in lines:
        stats["read"] += 1
        try:
            record = json.loads(line)
        except json.JSONDecodeError:
            stats["malformed_json"] += 1
            continue

        required = ("event_id", "timestamp", "event", "source")
        if not isinstance(record, dict) or any(
            not isinstance(record.get(key), str) or not record[key]
            for key in required
        ):
            stats["invalid_records"] += 1
            continue

        try:
            parsed = datetime.fromisoformat(
                record["timestamp"].replace("Z", "+00:00")
            )
        except ValueError:
            stats["invalid_records"] += 1
            continue

        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)
        normalized = parsed.astimezone(timezone.utc)

        event_id = record["event_id"]
        if event_id in seen:
            stats["duplicates"] += 1
            continue
        seen.add(event_id)

        record["timestamp"] = normalized.isoformat().replace("+00:00", "Z")
        events.append((normalized, record))

    events.sort(key=lambda item: item[0])
    results = [record for _instant, record in events]
    stats["accepted"] = len(results)
    return results, stats
```

Sort by the `datetime` instant, not the ISO string: fractional seconds have variable precision and may sort incorrectly as text. The sample is synthetic; it generates no network activity and attributes no intent.
"""
    if team == "blue" and number == "23":
        return """# Surrender — B23: Multi-source correlation

```python
import json
from collections import defaultdict
from datetime import datetime, timezone


def correlate_sources(sources):
    events = []
    seen = set()
    stats = {
        "read": 0,
        "accepted": 0,
        "duplicates": 0,
        "malformed_json": 0,
        "invalid_records": 0,
        "correlated_groups": 0,
        "unmatched_events": 0,
    }

    required = ("event_id", "timestamp", "service", "event", "run_id", "trace_id", "label")
    for source_file, lines in sources.items():
        for line in lines:
            stats["read"] += 1
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                stats["malformed_json"] += 1
                continue

            if (
                not isinstance(record, dict)
                or any(not isinstance(record.get(key), str) or not record[key] for key in required)
                or type(record.get("status")) is not int
            ):
                stats["invalid_records"] += 1
                continue

            try:
                parsed = datetime.fromisoformat(record["timestamp"].replace("Z", "+00:00"))
            except ValueError:
                stats["invalid_records"] += 1
                continue
            if parsed.tzinfo is None:
                parsed = parsed.replace(tzinfo=timezone.utc)
            normalized = parsed.astimezone(timezone.utc)

            duplicate_key = (source_file, record["event_id"])
            if duplicate_key in seen:
                stats["duplicates"] += 1
                continue
            seen.add(duplicate_key)
            record = dict(record)
            record["source_file"] = source_file
            record["timestamp"] = normalized.isoformat().replace("+00:00", "Z")
            events.append((normalized, record))

    events.sort(key=lambda item: (item[0], item[1]["event_id"]))
    results = [record for _instant, record in events]
    sources_by_trace = defaultdict(set)
    for record in results:
        key = (record["run_id"], record["trace_id"])
        sources_by_trace[key].add(record["source_file"])

    stats["correlated_groups"] = sum(
        1 for source_names in sources_by_trace.values() if len(source_names) > 1
    )
    stats["unmatched_events"] = sum(
        1
        for record in results
        if len(sources_by_trace[(record["run_id"], record["trace_id"])]) == 1
    )
    stats["accepted"] = len(results)
    return results, stats
```

Correlation requires both `run_id` and `trace_id`; sharing only one identifier between practice and reference does not prove that events belong to the same run. Results do not attribute intent or prove activity outside the synthetic package.
"""
    if team == "red" and number == "20":
        return """# Surrender — R20: API authorization matrix

1. Start only `red/20` with `src\\scripts\\iniciar-laboratorio.ps1 -Team red -Number 20`.
2. Run `python src\\laboratorio\\api-lab\\check_matrix.py`. The owner and anonymous cases should return `200` and `401`; Alice reading Bob's record returns `200` on the intentionally vulnerable target, although the safe expected result is `403`.
3. The script should exit nonzero because it compares results with the secure matrix and detects cross-owner access. Bodies and logs use synthetic subjects/data; tokens are not logged.
4. Purple 20 retests the reference, where the matrix should be `200, 403, 200, 401`. The correct control checks identity and ownership before returning the record.

Do not treat this fixed case as a general API security assessment or point tools at another host.
"""
    if team == "purple" and number == "20":
        return """# Surrender — P20: API test, logging, and remediation cycle

1. Start only `purple/20` with `src\\scripts\\iniciar-laboratorio.ps1 -Team purple -Number 20`.
2. Run `python src\\laboratorio\\api-lab\\compare_matrix.py`. Practice returns `200, 200, 200, 401`; the hardened reference returns `200, 403, 200, 401`. The intended change denies cross-owner reads while preserving owner access and anonymous rejection.
3. Correlate four cases with `docker compose logs api-practice api-reference`. Events include only synthetic identity, record ID, HTTP decision, and `SYNTHETIC` label; tokens must not be logged.
4. Retest by rerunning the comparator and confirming the full matrix passes. Practice demonstrates one specific flaw; the reference demonstrates the expected control, not general API security.
"""
    if team == "purple" and number == "24":
        return """# Surrender — P24: Integrated capstone

Implement the minimum policy in `starter.py`:

```python
def may_read_record(subject, owner):
    return (
        isinstance(subject, str)
        and bool(subject.strip())
        and isinstance(owner, str)
        and bool(owner.strip())
        and subject == owner
    )
```

Run the tests from `purple/24-capstone-integrado`. They should allow owner reads and deny empty identity, empty owner, and cross-owner reads. Then:

1. Run `python src\\laboratorio\\cert-prep\\verify_controls.py --full`.
2. Process events with the Blue 23 solution; correlate only pairs matching both `run_id` and `trace_id`.
3. Link HTTP statuses, policy, events, and flows in the ticket; hand off the finding to Blue and verify the independent retest.

Expected result: practice logs cross-owner 200 and the reference denies it with 403; the exposed synthetic web route is hidden in the reference; owner 200 and anonymous 401 are preserved. Do not infer intent or expand the lab's fixed targets.
"""
    artifact_line = f" Reference artifact: `{artifact}`. Use only data labeled synthetic." if artifact else ""
    return f"""# Surrender — {number}: {title}

**Expected reasoning:** {expected}{artifact_line}

A strong response respects scope, distinguishes facts from hypotheses, proposes proportionate mitigation, and defines a reproducible retest. The objective is to {objective.lower()}
"""


def build_team_index(team, entries):
    rows = []
    for number, (folder, title, objective, _exercise, _expected, _artifact, profile) in enumerate(entries):
        difficulty = DIFFICULTY[team][number]
        depth = PROFESSIONAL_DEPTH[team][number]
        _planning_label, minutes, _prerequisites = PLANNING[team][number]
        mode = f"Docker (`{profile}`)" if profile else "Offline"
        rows.append(f"| {number:02d} | [{title}]({folder}/GUIA.md) | {difficulty} | {depth} | {minutes} min | {mode} |")

    new_labs_note = (
        "Labs 21–24 add a guided integrated task (`D1/T3`), ambiguous analysis without operation (`D4/T1`), "
        "verifiable practice (`D3/T2`), and a multi-component capstone (`D4/T3`). Ratings 21–24 "
        "remain provisional until runtime testing and rubric pilots. Labs 25–29 add multi-zone DMZ, "
        "Kubernetes, cloud identity, and AI; those ratings are also provisional and are not certifications."
    )
    return f"""# {TEAM_LABELS[team]} track

**Spanish:** [README.es.md](README.es.md)

This track contains {len(entries)} numbered labs. Difficulty does not necessarily increase with each number. Every lab has a guide and a spoiler solution in `surrender/SOLUCION.md`.
`D1–D4` estimates complexity; `T0–T3` estimates demonstrated depth. These are not official NICE, SFIA, CREST, or OSCP equivalences. The first 20 are mostly guided/documentary analysis (`D1/D2`, `T0/T1`). {new_labs_note}

To select a Docker lab, run from the repository root:

```powershell
.\\src\\scripts\\iniciar-laboratorio.ps1 -Team {team} -Number 00
.\\src\\scripts\\detener-laboratorio.ps1
```

Replace `00` with the desired lab number. Labs marked Offline do not start containers.

| # | Lab | Difficulty | Depth | Minutes | Mode |
|---:|---|---|---|---:|---|
{chr(10).join(rows)}
"""


def main():
    parser = argparse.ArgumentParser(description="Generate the cybersecurity lab catalog.")
    parser.add_argument(
        "--refresh",
        action="store_true",
        help="Regenerate existing guides and indexes from the exercise matrix.",
    )
    args = parser.parse_args()

    for team, entries in LABS.items():
        if len(entries) != 30:
            raise ValueError(f"{team} must have exactly 30 labs")
        for catalog_name, catalog in (
            ("PLANNING", PLANNING),
            ("DIFFICULTY", DIFFICULTY),
            ("PROFESSIONAL_DEPTH", PROFESSIONAL_DEPTH),
        ):
            if len(catalog[team]) != len(entries):
                raise ValueError(
                    f"{catalog_name}[{team}] must have {len(entries)} entries"
                )
        if len(PREREQUISITES_EN[team]) != len(entries):
            raise ValueError(f"PREREQUISITES_EN[{team}] must have {len(entries)} entries")
        for expected_number, entry in enumerate(entries):
            folder, title, objective, exercise, expected, artifact, profile = entry
            number = folder.split("-", 1)[0]
            if number != f"{expected_number:02d}":
                raise ValueError(f"Invalid sequence: {team}/{folder}")
            lab_dir = ROOT / team / folder
            surrender_dir = lab_dir / "surrender"
            surrender_dir.mkdir(parents=True, exist_ok=True)

            guide_path = lab_dir / "GUIA.md"
            if args.refresh or not guide_path.exists():
                guide_path.write_text(
                    build_guide(team, number, title, objective, exercise, artifact, profile),
                    encoding="utf-8",
                )

            solution_path = surrender_dir / "SOLUCION.md"
            if args.refresh or not solution_path.exists():
                solution_text = build_solution(
                    team, number, title, objective, exercise, expected, artifact
                )
                solution_path.write_text(
                    f"**Spanish:** [Spoiler solution](SOLUCION.es.md)\n\n{solution_text}",
                    encoding="utf-8",
                )

            metadata = {
                "team": team,
                "number": number,
                "folder": folder,
                "title": title,
                "certification_track": CERTIFICATION_TRACKS[team],
                "certification_focus": CERTIFICATION_FOCI.get((team, number), ""),
                "objective": objective,
                "artifact": artifact,
                "compose_profile": profile,
                "services": SERVICES_BY_PROFILE.get(profile, []),
                "mode": "container" if profile else "offline",
                "difficulty": DIFFICULTY[team][expected_number],
                "difficulty_label": DIFFICULTY_LABELS[DIFFICULTY[team][expected_number]],
                "professional_depth": PROFESSIONAL_DEPTH[team][expected_number],
                "professional_depth_label": DEPTH_LABELS[PROFESSIONAL_DEPTH[team][expected_number]],
                "estimated_minutes": PLANNING[team][expected_number][1],
                "prerequisites": PREREQUISITES_EN[team][expected_number],
            }
            (lab_dir / "lab.json").write_text(
                json.dumps(metadata, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
        index_path = ROOT / team / "README.md"
        if args.refresh or not index_path.exists():
            index_path.write_text(build_team_index(team, entries), encoding="utf-8")
    print("Generated/verified 30 labs per team (90 total).")


if __name__ == "__main__":
    main()

