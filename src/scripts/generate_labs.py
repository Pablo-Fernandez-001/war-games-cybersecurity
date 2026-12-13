import json
import argparse
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]

# Each row: folder, title, objective, exercise, expected result, artifact, Compose profile.
LABS = {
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

TEAM_LABELS = {
    "red": "Red Team autorizado",
    "blue": "Blue Team defensivo",
    "purple": "Purple Team de validación",
}

CERTIFICATION_TRACKS = {
    "red": "CREST CCRTS, OffSec OSEP/PEN-300 y cursos Black Hat Training con examen opcional cuando se ofrezca; Red 00–29 es complemento, no preparación completa.",
    "blue": "GIAC GSE como ruta experta amplia; GCFA/GCIA como especializaciones defensivas y cursos Black Hat Training pertinentes; Blue 00–29 aporta práctica parcial.",
    "purple": "MITRE ATT&CK Defender Purple Teaming Methodology y validación cruzada Red/Blue; Purple 00–29 aporta práctica metodológica, no equivalencia.",
}

CERTIFICATION_FOCI = {
    ("red", "25"): "CCRTS/OSEP: alcance, arquitectura DMZ, hallazgo y retest; cobertura parcial y solo loopback.",
    ("red", "26"): "Análisis estático y formato CTF original; fundamento transferible, sin equivalencia de examen.",
    ("red", "27"): "Temas de hardening Kubernetes y contenedores de Black Hat Training; análisis defensivo, no operación sobre clústeres.",
    ("red", "28"): "Temas de identidad cloud de rutas avanzadas; revisión sintética, sin APIs ni cuentas cloud reales.",
    ("red", "29"): "CCRTS/OSEP: metodología de assessment y reporte integrado; no replica objetivos ni exámenes.",
    ("blue", "25"): "GSE/GCIA: correlación de telemetría y respuesta en servicios locales segmentados.",
    ("blue", "26"): "GSE/GCFA: análisis de auditoría Kubernetes y priorización basada en evidencia.",
    ("blue", "27"): "GSE/GCIH/GCFA: investigación de cambios de identidad y aprobación en registros sintéticos.",
    ("blue", "28"): "Temas de seguridad AI de Black Hat Training; triage defensivo, sin pruebas de evasión.",
    ("blue", "29"): "GSE/GCFA/GCIH: investigación multifuente, handoff y cierre verificable.",
    ("purple", "25"): "MITRE ATT&CK Defender Purple Teaming: prueba, señal, control corregido y retest.",
    ("purple", "26"): "Formato CTF/Fix-the-Flag original inspirado en eventos públicos; hardening, no equivalencia de credencial.",
    ("purple", "27"): "MITRE Purple: alinear cambio IAM, aprobación, detección y verificación.",
    ("purple", "28"): "MITRE Purple: validar controles y telemetría de servicio AI; no certificación AI.",
    ("purple", "29"): "MITRE Purple: ciclo integrado Red/Blue/retetest en infraestructura local aislada.",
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
    "D1": "Guiado: operación conocida con pasos explícitos",
    "D2": "Aplicado: evidencia acotada y alternativas limitadas",
    "D3": "Práctico: varios pasos independientes y resolución de problemas",
    "D4": "Avanzado: varios componentes, evidencia ambigua y decisiones con impacto",
}

DEPTH_LABELS = {
    "T0": "Exposición: reconocimiento o lectura guiada",
    "T1": "Muestra de trabajo: análisis acotado; la operación completa no se demuestra",
    "T2": "Operativo local: tarea ejecutable con resultado y verificación reproducibles",
    "T3": "Integrado: evidencia entre sistemas/roles, handoff, remediación y retest independiente",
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
    _planning_label, minutes, prerequisites = PLANNING[team][index]
    difficulty = DIFFICULTY[team][index]
    depth = PROFESSIONAL_DEPTH[team][index]
    if profile:
        profile_text = (
            f"El perfil Compose exclusivo es `{profile}`. Desde la raíz ejecuta "
            f"`src\\scripts\\iniciar-laboratorio.ps1 -Equipo {team} -Numero {number}`. "
            "El lanzador detiene otros servicios de este proyecto antes de iniciar este reto."
        )
        if "web-demo" in SERVICES_BY_PROFILE[profile]:
            profile_text += " Objetivo didáctico: `http://127.0.0.1:8080`."
        if "web-hardened" in SERVICES_BY_PROFILE[profile]:
            profile_text += " Referencia endurecida: `http://127.0.0.1:8081`."
        if "api-practice" in SERVICES_BY_PROFILE[profile]:
            profile_text += " API de práctica: `http://127.0.0.1:8082`."
        if "api-reference" in SERVICES_BY_PROFILE[profile]:
            profile_text += " API de referencia corregida: `http://127.0.0.1:8083`."
        if "dmz-gateway-practice" in SERVICES_BY_PROFILE[profile]:
            profile_text += " Gateway de práctica de la DMZ: `http://127.0.0.1:8084`; la API backend no publica puertos."
        if "dmz-gateway-reference" in SERVICES_BY_PROFILE[profile]:
            profile_text += " Gateway endurecido: `http://127.0.0.1:8085`; la API backend no publica puertos."
        if "blue-analyzer" in SERVICES_BY_PROFILE[profile]:
            profile_text += " El analizador es de una sola ejecución y termina al mostrar el resultado."
        profile_text += " Detén el reto con `src\\scripts\\detener-laboratorio.ps1`."
    else:
        profile_text = (
            "Este reto es offline/tabletop: no necesita contenedor ni consume recursos de Docker. "
            "Realiza únicamente el análisis del artefacto indicado."
        )
    artifact_text = f" Artefacto: `{artifact}`." if artifact else ""
    certification_focus = CERTIFICATION_FOCI.get((team, number))
    certification_focus_text = (
        f"**Foco orientativo del reto:** {certification_focus}  \n"
        if certification_focus
        else ""
    )
    return f"""# {number} — {title}

**Equipo:** {TEAM_LABELS[team]}.  
**Dificultad del reto:** {difficulty} — {DIFFICULTY_LABELS[difficulty]}.  
**Profundidad profesional demostrada:** {depth} — {DEPTH_LABELS[depth]}.  
**Ruta de certificación orientativa:** {CERTIFICATION_TRACKS[team]} Consulta `src\\CERTIFICACIONES.md`; no es equivalencia oficial.  
{certification_focus_text}
**Tiempo estimado:** {minutes} min (estimación, aún no medida con cohortes).  
**Prerrequisitos:** {prerequisites}  
**Objetivo:** {objective}

## Preparación

Lee `../../src/REGLAS.md`. {profile_text}{artifact_text}

## Ejercicio

1. Confirma el alcance exacto y registra hora, fuente y evidencia sintética.
2. {exercise}
3. Explica impacto y límites de la conclusión; no pruebes sistemas ni dispositivos ajenos.
4. Propón una mitigación o detección y define cómo comprobarías el retest.

## Entrega

Una ficha breve con objetivo, observación, evidencia, riesgo, control y criterio de cierre. No guardes secretos ni datos personales.
"""


SOLUTION_OVERRIDES = {
    ("red", "25"): """# Surrender — R25: Assessment de DMZ multi-zona

1. En `compose.yaml`, confirma que solo `dmz-gateway-practice` publica `127.0.0.1:8084`; `dmz-api-practice` no tiene `ports` y solo pertenece a la red `application`.
2. Ejecuta `verify_matrix.py --mode practice`. Salud, propietario, identidad cruzada y anónimo devuelven 200 en este objetivo deliberadamente vulnerable. La lectura cruzada/anónima del registro `SYNTHETIC-ALPHA` es el hallazgo; no es una autorización segura.
3. La corrección debe comprobar identidad y propietario antes de devolver el registro; no basta con esconder la ruta o el backend.
4. El retest de referencia está en Purple 25 y debe mantener propietario 200, cruce 403 y anónimo 403. El gateway de práctica sirve solo al alcance loopback documentado.
""",
    ("red", "26"): """# Surrender — R26: CTF original de análisis estático

Lee `branching_demo_x86_64.s` como fuente, sin compilar ni ejecutar. `%rdi` es el argumento; `test` seguido de `jl` y `je` separa negativo, cero y positivo. El valor de retorno en `%eax` es respectivamente `-1`, `0` o `1`. No hay llamadas al sistema ni acceso a memoria. Reporta esta interpretación y el límite: leer una función no prueba comportamiento de un programa mayor.
""",
    ("red", "27"): """# Surrender — R27: Postura Kubernetes

Los seis eventos son sintéticos. Prioriza el binding de alcance `cluster` con regla `*/*` (`kube-003/004`); después limita el token automático (`kube-002`), exige contexto no-root y deshabilita elevación (`kube-001`), verifica procedencia de imagen (`kube-005`) y define default-deny con excepciones mínimas (`kube-006`). Ningún evento demuestra abuso o acceso al clúster.
""",
    ("red", "28"): """# Surrender — R28: Identidad cloud

`service-demo` pasa de `resource.read` en `project-demo` a `resource.admin` en `tenant-demo` (`iam-003/004`); el registro de aprobación (`iam-005`) está ausente. El acceso de `analyst-7` muestra MFA satisfecho desde dispositivo gestionado (`iam-001/006`) y no prueba relación con el cambio. Recomienda reducir el permiso al recurso necesario, exigir ticket aprobado y retestar la política en papel.
""",
    ("red", "29"): """# Surrender — R29: Capstone DMZ

`verify_matrix.py --mode full` debe producir practice/reference: health `200/200`, propietario `200/200`, cruce `200/403`, anónimo `200/403`. Correlaciona únicamente los `trace_id` fijos y las etiquetas `SYNTHETIC`. El reporte debe señalar que solo los gateways publican `127.0.0.1:8084/8085`; las APIs están en `application` sin puertos del host. Entrega la corrección por handoff a Blue/Purple y valida el retest independiente.
""",
    ("blue", "25"): """# Surrender — B25: Detección en DMZ

Ejecuta la matriz fija y correlaciona los eventos gateway/API por `trace_id`. Para `dmz-cross-owner`, la práctica registra 200 y la referencia 403; `dmz-owner` permanece 200 en ambas. Distingue el estado observado del riesgo: la práctica autoriza una identidad cruzada. Los eventos registran identidad sintética, estado y traza, no el cuerpo del registro. Las APIs no tienen publicación al host.
""",
    ("blue", "26"): """# Surrender — B26: Hunt Kubernetes

Ordena `kube-001` a `kube-006` por tiempo y agrupa por cluster, namespace y principal. La prioridad es regla `*/*` con alcance cluster (`kube-003/004`), seguida por elevación/token (`kube-001/002`), imagen sin firma (`kube-005`) y ausencia de default-deny (`kube-006`). Es señal de postura y no evidencia de explotación; anota qué logs de autorización y procedencia faltan.
""",
    ("blue", "27"): """# Surrender — B27: Hunt de identidad cloud

La secuencia relevante es `iam-003` lectura acotada, `iam-004` privilegio admin tenant y `iam-005` aprobación faltante. Agrupa por `principal=service-demo`, tenant y hora; crea una alerta de cambio de privilegio sin ticket. `analyst-7` es otra identidad y sus inicios de sesión no atribuyen la modificación ni prueban compromiso.
""",
    ("blue", "28"): """# Surrender — B28: Triage AI

`ai-002` confirma scope válido, `ai-003` deniega la herramienta, `ai-004` redacta campos sensibles y `ai-006` solicita revisión al faltar contexto en `ai-005`. La respuesta segura es escalar el caso ambiguo y conservar el mínimo de metadatos. No se debe inferir fuga ni intentar sortear la política.
""",
    ("blue", "29"): """# Surrender — B29: Capstone SOC DMZ

La matriz esperada es `200/200` para salud y propietario, `200/403` para acceso cruzado y `200/403` para anónimo (práctica/referencia). Une los logs solo por `trace_id`, conserva event IDs y etiqueta `SYNTHETIC`; entrega un ticket con alcance, decisión, control correctivo, responsable y retest. No atribuyas intención; el estado 200 de práctica demuestra solo el fallo de autorización del caso.
""",
    ("purple", "25"): """# Surrender — P25: Validación Purple de DMZ

La matriz full devuelve practice/reference: salud `200/200`, propietario `200/200`, cruce `200/403`, anónimo `200/403`. Correlaciona los logs por `trace_id`; Blue debe alertar el cruce 200 y Red debe limitarse a los destinos loopback fijos. El control de corrección exige identidad propietaria en API; retest positivo y negativo confirma que no se rompe lectura legítima.
""",
    ("purple", "26"): """# Surrender — P26: Fix-the-Flag original

Para cada hallazgo del paquete, define una configuración corregida y prueba: `runAsNonRoot=true`, `allowPrivilegeEscalation=false`, token automático deshabilitado salvo necesidad justificada, RBAC limitado a recursos/verbos concretos y namespace, procedencia de imagen verificada, y default-deny con excepciones documentadas. La entrega es manifiesto propuesto y criterios de aceptación; no se despliega clúster ni se copian flags.
""",
    ("purple", "27"): """# Surrender — P27: Ciclo de identidad cloud

Permite únicamente lectura del recurso del proyecto con rol mínimo. El cambio a `resource.admin` en todo el tenant debe rechazarse si carece de ticket aprobado (`iam-004/005`). Blue detecta el cambio por principal/tiempo; Red documenta el control sin llamar a una nube; Purple valida aprobación, scope y retest sobre la secuencia sintética.
""",
    ("purple", "28"): """# Surrender — P28: Validación Purple de AI

Los tests positivos deben permitir una recuperación dentro del tenant y una herramienta autorizada. Los negativos deben denegar cruce de tenant y herramienta no autorizada, redactar email/ID de cuenta y escalar cuando falte contexto. Relaciona cada decisión con logs `ai-002` a `ai-006`; no incluyas prompts de evasión ni datos personales.
""",
    ("purple", "29"): """# Surrender — P29: Capstone Purple multi-zona

La matriz completa valida health y propietario `200` en ambos lados, cruce y anónimo `200` solo en práctica y `403` en referencia. El gateway está en DMZ y application; cada API solo en application, sin puertos publicados, y las redes son internas. El ticket enlaza evidencia por traza, detección, corrección, retest independiente, riesgo residual y parada del perfil Docker.
""",
}


def build_solution(team, number, title, objective, exercise, expected, artifact):
    if (team, number) in SOLUTION_OVERRIDES:
        return SOLUTION_OVERRIDES[(team, number)]
    if team == "blue" and number == "20":
        return """# Surrender — B20: Parser de telemetría ruidosa

Una solución correcta conserva el primer registro con `event_id` único, normaliza todas las fechas a UTC, ordena por instante y separa JSON inválido de registros con esquema/fecha inválidos.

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

La ordenación usa el instante `datetime`, no la cadena ISO: las fracciones de segundo tienen precisión variable y pueden quedar mal ordenadas lexicográficamente. La muestra es sintética; no genera actividad de red ni atribuye intención.
"""
    if team == "blue" and number == "23":
        return """# Surrender — B23: Correlación multifuente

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

La correlación exige simultáneamente `run_id` y `trace_id`; compartir solo un identificador entre práctica y referencia no demuestra que dos eventos pertenezcan a la misma ejecución. Los resultados no atribuyen intención ni prueban actividad fuera del paquete sintético.
"""
    if team == "red" and number == "20":
        return """# Surrender — R20: Matriz de autorización de API

1. Inicia solo `red/20` con `src\\scripts\\iniciar-laboratorio.ps1 -Equipo red -Numero 20`.
2. Ejecuta `python src\\laboratorio\\api-lab\\check_matrix.py`. El caso del propietario y el anónimo deben dar `200` y `401`; el propietario de Alice leyendo el registro de Bob da `200` en el objetivo intencionalmente vulnerable, aunque el resultado seguro esperado es `403`.
3. El script debe terminar con código distinto de cero: compara con la matriz segura, por lo que señala el fallo cruzado. Los cuerpos y registros usan sujetos y datos sintéticos; no se registran tokens.
4. El retest de referencia está en el laboratorio Purple 20: allí la matriz debe ser `200, 403, 200, 401`. El control correcto comprueba identidad y propietario antes de devolver el registro.

No interpretes este caso fijo como una prueba de seguridad general de APIs ni apuntes herramientas a otro host.
"""
    if team == "purple" and number == "20":
        return """# Surrender — P20: Ciclo API, registro y corrección

1. Inicia solo `purple/20` con `src\\scripts\\iniciar-laboratorio.ps1 -Equipo purple -Numero 20`.
2. Ejecuta `python src\\laboratorio\\api-lab\\compare_matrix.py`. La práctica responde `200, 200, 200, 401`; la referencia endurecida responde `200, 403, 200, 401`. El cambio deliberado es denegar la lectura cruzada, preservando lectura propia y rechazo anónimo.
3. Correlaciona los cuatro casos con `docker compose logs api-practice api-reference`. Los eventos solo incluyen identidad sintética, identificador de registro, decisión HTTP y etiqueta `SYNTHETIC`; no deben registrar tokens.
4. El retest reproducible es volver a ejecutar el comparador y comprobar que la matriz completa pasa. La práctica evidencia un fallo específico y la referencia demuestra el control previsto; no demuestra seguridad de una API general.
"""
    if team == "purple" and number == "24":
        return """# Surrender — P24: Capstone integrado

Implementa la política mínima en `starter.py`:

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

Ejecuta las pruebas desde `purple/24-capstone-integrado`. Deben permitir lectura del propietario y denegar identidad vacía, propietario vacío y lectura cruzada. Después:

1. Ejecuta `python src\\laboratorio\\cert-prep\\verify_controls.py --full`.
2. Procesa los eventos con la solución de Blue 23; correlaciona únicamente pares que coincidan en `run_id` y `trace_id`.
3. Enlaza estados HTTP, política, eventos y flujos en el ticket; entrega el hallazgo a Blue y verifica el retest independiente.

Resultado esperado: la práctica registra el cruce 200 y la referencia lo deniega con 403; la ruta web sintética expuesta queda oculta en la referencia; propietario 200 y anónimo 401 se conservan. No atribuyas intención y no amplíes los destinos fijos del laboratorio.
"""
    artifact_line = f" Artefacto de referencia: `{artifact}`. Usa únicamente datos etiquetados como sintéticos." if artifact else ""
    return f"""# Surrender — {number}: {title}

**Razonamiento esperado:** {expected}{artifact_line}

Una respuesta sólida respeta el alcance, diferencia hechos de hipótesis, propone una mitigación proporcionada y define un retest reproducible. El objetivo del ejercicio es {objective.lower()}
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
        "Los laboratorios 21–24 añaden una tarea guiada integrada (`D1/T3`), "
        "análisis ambiguo sin operación (`D4/T1`), práctica verificable (`D3/T2`) "
        "y un capstone multi-componente (`D4/T3`). Las clasificaciones 21–24 "
        "son provisionales hasta probar el runtime y pilotear la rúbrica. "
        "Los 25–29 añaden DMZ multi-zona, Kubernetes, identidad cloud y AI; "
        "sus ratings también son provisionales y no equivalen a certificaciones."
    )
    return f"""# Ruta {TEAM_LABELS[team]}

Hay {len(entries)} laboratorios numerados. El número no implica que la dificultad suba estrictamente de uno al siguiente. Cada reto tiene su guía y la solución con spoilers en `surrender/SOLUCION.md`.
`D1–D4` estima complejidad; `T0–T3` estima profundidad demostrada. No son equivalencias oficiales NICE, SFIA, CREST u OSCP. Los primeros 20 son mayormente análisis guiado/documental (`D1/D2`, `T0/T1`). {new_labs_note}

Para escoger un reto ejecutable con Docker, usa desde la raíz:

```powershell
.\\src\\scripts\\iniciar-laboratorio.ps1 -Equipo {team} -Numero 00
.\\src\\scripts\\detener-laboratorio.ps1
```

Reemplaza `00` por el número deseado. Los retos indicados como Offline no inician contenedores.

| # | Laboratorio | Dificultad | Profundidad | Minutos | Ejecución |
|---:|---|---|---|---:|---|
{chr(10).join(rows)}
"""


def main():
    parser = argparse.ArgumentParser(description="Genera el catálogo de laboratorios.")
    parser.add_argument(
        "--refresh",
        action="store_true",
        help="Regenerar guías e índices existentes usando la matriz de ejercicios.",
    )
    args = parser.parse_args()

    for team, entries in LABS.items():
        if len(entries) != 30:
            raise ValueError(f"{team} debe tener exactamente 30 laboratorios")
        for catalog_name, catalog in (
            ("PLANNING", PLANNING),
            ("DIFFICULTY", DIFFICULTY),
            ("PROFESSIONAL_DEPTH", PROFESSIONAL_DEPTH),
        ):
            if len(catalog[team]) != len(entries):
                raise ValueError(
                    f"{catalog_name}[{team}] debe tener {len(entries)} entradas"
                )
        for expected_number, entry in enumerate(entries):
            folder, title, objective, exercise, expected, artifact, profile = entry
            number = folder.split("-", 1)[0]
            if number != f"{expected_number:02d}":
                raise ValueError(f"Secuencia inválida: {team}/{folder}")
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
                solution_path.write_text(
                    build_solution(team, number, title, objective, exercise, expected, artifact),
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
                "prerequisites": PLANNING[team][expected_number][2],
            }
            (lab_dir / "lab.json").write_text(
                json.dumps(metadata, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
        index_path = ROOT / team / "README.md"
        if args.refresh or not index_path.exists():
            index_path.write_text(build_team_index(team, entries), encoding="utf-8")
    print("Generados/verificados 30 laboratorios por equipo (90 en total).")


if __name__ == "__main__":
    main()

