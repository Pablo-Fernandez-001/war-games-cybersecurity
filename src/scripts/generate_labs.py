import json
import argparse
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]

# Each row: folder, title, objective, exercise, expected result, artifact, Compose profile.
LAB_PATHS = {
    'red': [
        ("00-duckling", "", "red-00"),
        ("01-known-http-routes", "", "red-01"),
        ("02-demo-configuration", "", "red-02"),
        ("03-offline-flow-analysis", "../../src/labs/synthetic/network/flows.csv", ""),
        ("04-hijacked-day", "../../src/labs/synthetic/incident/timeline.jsonl", ""),
        ("05-http-header-inventory", "", "red-05"),
        ("06-threat-modeling", "", ""),
        ("07-identity-review", "", ""),
        ("08-input-validation-review", "", ""),
        ("09-api-contracts", "", ""),
        ("10-network-segmentation", "", ""),
        ("11-dns-log-forensics", "../../src/labs/synthetic/dns/queries.csv", ""),
        ("12-synthetic-ble", "../../src/labs/synthetic/bluetooth/advertisements.jsonl", ""),
        ("13-encoding-not-encryption", "../../src/labs/synthetic/decoding/message.txt", ""),
        ("14-static-assembly-analysis", "../../src/labs/synthetic/reverse/sum_x86_64.s", ""),
        ("15-cloud-iam-tabletop", "", ""),
        ("16-container-configuration", "", ""),
        ("17-synthetic-secret-handling", "../../src/labs/synthetic/data/records.jsonl", ""),
        ("18-professional-report", "", ""),
        ("19-red-capstone", "../../src/labs/behavior-sim/README.md", "red-19"),
        ("20-local-api-authorization-matrix", "../../src/labs/api-lab/README.md", "red-20"),
        ("21-guided-finding-handoff", "../../src/labs/api-lab/README.md", "red-21"),
        ("22-contradictory-evidence", "../../src/labs/cert-prep/evidence", ""),
        ("23-local-multi-point-verification", "../../src/labs/cert-prep/README.md", "red-23"),
        ("24-integrated-assessment", "../../src/labs/cert-prep/README.md", "red-24"),
        ("25-multi-zone-dmz-assessment", "../../src/labs/dmz-range/README.md", "red-25"),
        ("26-original-static-analysis", "../../src/labs/synthetic/reverse/branching_demo_x86_64.s", ""),
        ("27-kubernetes-posture", "../../src/labs/cert-prep/evidence/kubernetes-audit.jsonl", ""),
        ("28-cloud-identity-assessment", "../../src/labs/cert-prep/evidence/cloud-identity-events.jsonl", ""),
        ("29-dmz-capstone", "../../src/labs/dmz-range/README.md", "red-29"),
    ],
    'blue': [
        ("00-duckling", "../../src/labs/blue/data/events.jsonl", "blue-00"),
        ("01-web-baseline", "../../src/labs/blue/data/events.jsonl", "blue-01"),
        ("02-headers-and-hardening", "", "blue-02"),
        ("03-event-quality", "", "blue-03"),
        ("04-hijacked-day", "../../src/labs/synthetic/incident/timeline.jsonl", ""),
        ("05-offline-network-flows", "../../src/labs/synthetic/network/flows.csv", ""),
        ("06-ble-telemetry", "../../src/labs/synthetic/bluetooth/advertisements.jsonl", ""),
        ("07-detection-logic", "../../src/labs/blue/data/events.jsonl", ""),
        ("08-initial-incident-investigation", "../../src/labs/synthetic/incident/timeline.jsonl", ""),
        ("09-data-minimization", "../../src/labs/synthetic/data/records.jsonl", ""),
        ("10-docker-hardening", "", ""),
        ("11-identity-logs", "", ""),
        ("12-vulnerability-management", "", ""),
        ("13-threats-and-controls", "", ""),
        ("14-ransomware-tabletop", "../../src/labs/behavior-sim/README.md", "blue-14"),
        ("15-cloud-iam-review", "", ""),
        ("16-static-code-review", "../../src/labs/synthetic/reverse/sum_x86_64.s", ""),
        ("17-alert-tuning", "../../src/labs/blue/data/events.jsonl", ""),
        ("18-purple-validation", "", ""),
        ("19-blue-response-capstone", "../../src/labs/synthetic/incident/timeline.jsonl", ""),
        ("20-noisy-telemetry-parser", "data/events.jsonl", ""),
        ("21-guided-incident-closure", "../../src/labs/cert-prep/evidence", ""),
        ("22-ambiguous-evidence-triage", "../../src/labs/cert-prep/evidence", ""),
        ("23-multi-source-correlation", "../../src/labs/cert-prep/evidence", ""),
        ("24-integrated-response-retest", "../../src/labs/cert-prep/README.md", ""),
        ("25-segmented-dmz-detection", "../../src/labs/dmz-range/README.md", "blue-25"),
        ("26-kubernetes-audit-hunt", "../../src/labs/cert-prep/evidence/kubernetes-audit.jsonl", ""),
        ("27-cloud-identity-hunt", "../../src/labs/cert-prep/evidence/cloud-identity-events.jsonl", ""),
        ("28-ai-service-triage", "../../src/labs/cert-prep/evidence/ai-service-events.jsonl", ""),
        ("29-soc-dmz-capstone", "../../src/labs/dmz-range/README.md", "blue-29"),
    ],
    'purple': [
        ("00-duckling", "", "purple-00"),
        ("01-web-acceptance-test", "", "purple-01"),
        ("02-hardening-validation", "", "purple-02"),
        ("03-event-correlation", "../../src/labs/blue/data/events.jsonl", "purple-03"),
        ("04-hijacked-day", "../../src/labs/synthetic/incident/timeline.jsonl", ""),
        ("05-flow-and-alert-validation", "../../src/labs/synthetic/network/flows.csv", ""),
        ("06-ble-privacy", "../../src/labs/synthetic/bluetooth/advertisements.jsonl", ""),
        ("07-controlled-decoding", "../../src/labs/synthetic/decoding/message.txt", ""),
        ("08-assembly-review", "../../src/labs/synthetic/reverse/sum_x86_64.s", ""),
        ("09-data-minimization", "../../src/labs/synthetic/data/records.jsonl", ""),
        ("10-segmentation-review", "", ""),
        ("11-identity-and-alerts", "", ""),
        ("12-verifiable-recovery", "../../src/labs/behavior-sim/README.md", "purple-12"),
        ("13-cloud-controls", "", ""),
        ("14-web-policy", "", "purple-14"),
        ("15-telemetry-coverage", "", ""),
        ("16-finding-prioritization", "", ""),
        ("17-coordinated-response", "../../src/labs/synthetic/incident/timeline.jsonl", ""),
        ("18-regression-testing", "", ""),
        ("19-purple-incident-capstone", "../../src/labs/synthetic/incident/timeline.jsonl", ""),
        ("20-api-record-cycle", "../../src/labs/api-lab/README.md", "purple-20"),
        ("21-guided-purple-cycle", "../../src/labs/api-lab/README.md", "purple-21"),
        ("22-ambiguous-evidence-review", "../../src/labs/cert-prep/evidence", ""),
        ("23-multi-point-regression", "../../src/labs/cert-prep/README.md", "purple-23"),
        ("24-integrated-capstone", "../../src/labs/cert-prep/README.md", "purple-24"),
        ("25-purple-dmz-validation", "../../src/labs/dmz-range/README.md", "purple-25"),
        ("26-kubernetes-fix-the-flag", "../../src/labs/cert-prep/evidence/kubernetes-audit.jsonl", ""),
        ("27-cloud-identity-cycle", "../../src/labs/cert-prep/evidence/cloud-identity-events.jsonl", ""),
        ("28-ai-control-validation", "../../src/labs/cert-prep/evidence/ai-service-events.jsonl", ""),
        ("29-integrated-multi-zone-capstone", "../../src/labs/dmz-range/README.md", "purple-29"),
    ],
}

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
        ("Red behavior simulation: scope and controls", "Assess a fixed fictional campaign and validate boundaries without executing malware.", "Run stages D1–D4; diagram the virtual trust edges, identify evidence gaps, and propose in-scope control tests. Change only the simulator's virtual isolation controls.", "Provide a threat-informed test plan, evidence map, and limitations; all actions affect only in-memory fictional assets."),
        ("Local API authorization matrix", "Verify four authorization decisions on a local target with fictional identities and records.", "Run `python src\\labs\\api-lab\\check_matrix.py`; classify responses with the access matrix and document synthetic evidence. A nonzero exit is expected when the cross-owner case is detected.", "The owner may read their record; another user must be denied; missing identity must be rejected. The starter intentionally lacks one control."),
        ("Guided finding handoff", "Complete an authorized cycle from known test through retest with explicit steps.", "Run the fixed Red 20 matrix, hand Blue the observed cross-owner result, then use Purple 21 to verify denial and owner access. Do not change scope or cases.", "Record scope, practice statuses 200/200/200/401, fictional owner, handoff, and reference retest 200/403/200/401."),
        ("Contradictory evidence package", "Analyze multi-service evidence with partially inconsistent timestamps, versions, and traces.", "Review `scope.json`, web/API events, and `flows.csv`; distinguish observations, hypotheses, and uncorrelatable data. Submit analysis only; do not test or change services.", "Identify the practice cross-owner 200, reference 403, and synthetic web exposure; preserve run/trace uncertainty and do not infer intent."),
        ("Local multi-point verification", "Run fixed tests on two local services and assess results without expanding scope.", "Start `red-23` and run `python src\\labs\\cert-prep\\verify_controls.py --practice`; compare the known web route and API matrix to acceptance criteria.", "Reproduce only expected local statuses and label evidence; report differences without expansive retries."),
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
        ("Ransomware-like behavior simulation", "Detect and contain a staged fictional incident without executing malware or changing files.", "Run stages D1–D4; correlate synthetic process, trust-edge, impact, and recovery events. Compare baseline with `--isolate` and `--protect-backup` counterfactuals.", "Explain alert confidence, false-positive tradeoffs, containment scope, and recovery evidence; only virtual state changes."),
        ("Cloud IAM review", "Review permissions on paper.", "Assess a fictional permission policy and record separation of duties.", "Minimize and review permissions; make no changes in real clouds."),
        ("Static code review", "Recognize safe practices in a small benign sample.", "Read the assembly example and explain its function, registers, and analysis limits.", "Analyze statically; do not execute or turn it into a payload."),
        ("Alert tuning", "Reduce false positives with synthetic benign cases.", "Add a benign control to the detection hypothesis and assess its effect.", "Distinguish health-checks from simulated reads and explain the decision."),
        ("Purple validation", "Check detection and mitigation with a repeatable case.", "Define precondition, expected signal, evidence, and retest criteria.", "Cover positive and negative tests within local scope."),
        ("Blue capstone: response", "Coordinate triage, decisions, and communication in a tabletop.", "Analyze the fictional timeline, write an escalation decision, and plan improvements.", "Respond proportionally and reversibly using synthetic evidence."),
        ("Noisy telemetry parser", "Build a reproducible parser that normalizes timestamps and handles malformed and duplicate events.", "Complete `starter.py` under `blue/20-noisy-telemetry-parser` and run its unit tests; preserve discard traceability, compare controls, and justify results.", "Produce a sorted timeline, preserve IDs, count duplicates and invalid records, and pass positive/negative tests."),
        ("Guided incident closure", "Follow a runbook from a known alert through evidence, handoff, and retest.", "Use Red 21's synthetic record, verify four matrix events, classify the control failure, and file a ticket for Purple 21 retest.", "Record event IDs, observed status, fictional owner, stop condition, and corrected result; include no credentials or real data."),
        ("Ambiguous evidence triage", "Assess correlated signals with partially conflicting timestamps and results.", "Analyze the shared package and build a confidence-rated timeline; distinguish duplicates, benign noise, practice execution, and reference retest. Do not code or change controls.", "Identify the practice cross-owner case and version/run uncertainty; request more evidence before declaring an incident."),
        ("Multi-source correlation", "Build a parser to normalize and correlate synthetic web/API events.", "Complete `starter.py` under `blue/23-multi-source-correlation`; normalize UTC, deduplicate per source, and correlate only matching run and trace IDs.", "Tests cover ordering, fractional precision, invalid records, duplicates, unmatched traces, and the sample package."),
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
        ("Purple containment and recovery validation", "Independently verify that simulated controls reduce virtual impact without isolating unrelated assets.", "Run stages D1–D4 in baseline and controlled modes; test positive, negative, benign-noise, delayed-event, and recovery cases.", "Show repeatable control results, bounded virtual isolation, residual impact, evidence gaps, and an independent recovery retest; do not claim real service availability."),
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
        (folder, *LABS_EN[team][index], artifact, profile)
        for index, (folder, artifact, profile) in enumerate(entries)
    ]
    for team, entries in LAB_PATHS.items()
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
    ("red", "19"): "Advanced Red methodology: scope a safe behavior simulation, map trust boundaries, and produce a controlled test plan.",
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
    ("blue", "14"): "GSE/GCFA/GCIH topics: behavioral detection, evidence quality, proportional containment, and recovery validation.",
    ("purple", "25"): "MITRE ATT&CK Defender Purple Teaming: test, signal, corrected control, and retest.",
    ("purple", "26"): "Original CTF/Fix-the-Flag format inspired by public events; hardening, not credential equivalence.",
    ("purple", "27"): "MITRE Purple topics: align IAM change, approval, detection, and verification.",
    ("purple", "28"): "MITRE Purple topics: validate AI-service controls and telemetry; not an AI certification.",
    ("purple", "29"): "MITRE Purple topics: integrated Red/Blue/retest cycle in isolated local infrastructure.",
    ("purple", "12"): "MITRE Purple topics: independently validate detection, containment, backup controls, and recovery.",
}

ESTIMATED_MINUTES = {
    'red': [15, 15, 20, 20, 30, 20, 25, 30, 20, 25, 30, 20, 20, 15, 30, 30, 30, 25, 30, 180, 90, 45, 120, 90, 240, 120, 75, 90, 90, 240],
    'blue': [15, 20, 20, 25, 40, 20, 20, 30, 40, 25, 30, 20, 35, 30, 180, 30, 20, 30, 40, 60, 150, 45, 120, 180, 240, 120, 90, 90, 75, 240],
    'purple': [25, 30, 35, 35, 60, 30, 20, 15, 30, 25, 30, 30, 180, 35, 25, 35, 35, 50, 30, 60, 120, 60, 120, 90, 240, 180, 90, 90, 75, 240],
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
        "Read the safety rules and D/T rubric; distinguish virtual events from real system evidence.",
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
        "Read synthetic JSONL, reason about endpoint telemetry gaps, and know incident containment and recovery fundamentals.",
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
        "Know incident roles, evidence preservation, network segmentation, backups, and restoration validation.",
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
        "D2", "D2", "D2", "D1", "D1", "D2", "D2", "D1", "D2", "D4",
        "D2", "D1", "D4", "D3", "D4",
        "D4", "D3", "D4", "D3", "D4",
    ],
    "blue": [
        "D1", "D1", "D1", "D2", "D2", "D2", "D2", "D2", "D2", "D2",
        "D2", "D2", "D2", "D2", "D4", "D2", "D1", "D2", "D2", "D2",
        "D3", "D1", "D4", "D3", "D4",
        "D4", "D4", "D4", "D3", "D4",
    ],
    "purple": [
        "D2", "D2", "D2", "D2", "D2", "D2", "D2", "D1", "D1", "D2",
        "D2", "D2", "D4", "D2", "D1", "D2", "D2", "D2", "D2", "D2",
        "D3", "D1", "D4", "D3", "D4",
        "D4", "D3", "D4", "D3", "D4",
    ],
}

PROFESSIONAL_DEPTH = {
    "red": [
        "T0", "T0", "T0", "T1", "T1", "T0", "T1", "T1", "T1", "T1",
        "T1", "T1", "T1", "T0", "T0", "T1", "T1", "T0", "T1", "T3",
        "T2", "T3", "T1", "T2", "T3",
        "T2", "T1", "T1", "T1", "T3",
    ],
    "blue": [
        "T0", "T0", "T0", "T1", "T1", "T1", "T1", "T1", "T1", "T1",
        "T1", "T1", "T1", "T1", "T3", "T1", "T0", "T1", "T1", "T1",
        "T2", "T3", "T1", "T2", "T3",
        "T2", "T1", "T1", "T1", "T3",
    ],
    "purple": [
        "T1", "T1", "T1", "T1", "T1", "T1", "T1", "T0", "T0", "T1",
        "T1", "T1", "T3", "T1", "T0", "T1", "T1", "T1", "T1", "T1",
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
    "red-19": ["behavior-sim-red"],
    "blue-00": ["blue-analyzer"],
    "blue-01": ["blue-analyzer"],
    "blue-02": ["web-hardened"],
    "blue-03": ["blue-analyzer"],
    "blue-14": ["behavior-sim-blue"],
    "purple-00": ["web-demo", "web-hardened"],
    "purple-01": ["web-demo", "web-hardened"],
    "purple-02": ["web-demo", "web-hardened"],
    "purple-03": ["blue-analyzer"],
    "purple-12": ["behavior-sim-purple"],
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


BASE_SOLUTION_STEPS = {
    "red": [
        ("Start Red 00 and request only `http://127.0.0.1:8080/`.", "Record the status, content type, and the exact loopback target.", "Conclude only what the response proves; do not enumerate other routes."),
        ("Request only `/` and `/health` on the local target.", "Record method, status, and content type for each known route.", "Compare both responses with the guide and stop without guessing additional paths."),
        ("Request `/public-config` on the local practice service.", "Identify the disclosed debug setting and `DEMO-NOT-A-SECRET` marker.", "Report synthetic configuration exposure, not a real credential or proven compromise."),
        ("Open `src/labs/synthetic/network/flows.csv` without generating traffic.", "Group rows by source and order them by timestamp.", "Describe the observed pattern and state why metadata cannot identify an actor."),
        ("Read `src/labs/synthetic/incident/timeline.jsonl` and sort events by time.", "Separate direct observations from decisions and hypotheses.", "Report the fictional timeline with no actor attribution or external validation."),
        ("Start Red 05 and inspect only the documented local web response headers.", "Record each present and absent security header.", "Recommend the smallest header change and specify a local retest."),
        ("List the fictional system's assets and trust boundaries.", "For each top risk, write condition, impact, and an existing or proposed control.", "Prioritize by impact and likelihood; do not turn the model into an attack chain."),
        ("Review the fictional authentication, MFA, session, and recovery requirements.", "Compare each requirement with phishing-resistant MFA, expiry, and auditable recovery.", "List policy gaps and a verification criterion without testing real accounts."),
        ("Inspect the supplied form-validation pseudocode.", "Check type, length, allowed values, and error handling for every input.", "Recommend server-side allowlisting and a negative test for each invalid category."),
        ("Read the fictional API contract operation by operation.", "For each method, identify caller, authorization rule, and minimum response fields.", "Mark missing object-level authorization and specify an owner/other-user/anonymous test matrix."),
        ("Read `compose.yaml` and sketch service-to-network membership.", "Mark host-published loopback ports, internal networks, and networkless services.", "Identify the gateway as the only multi-homed DMZ component and list any unnecessary exposure."),
        ("Open `src/labs/synthetic/dns/queries.csv` and group rows by client and queried name.", "Compare repetition and timing; keep reserved example domains offline.", "Write one observation and one alternative explanation without making DNS queries."),
        ("Read `src/labs/synthetic/bluetooth/advertisements.jsonl`.", "Compare synthetic UUID, RSSI, and labels across rows.", "Explain why RSSI does not establish location or identity; do not access a radio."),
        ("Read `src/labs/synthetic/decoding/message.txt` and identify its encoding.", "Decode the sample locally with a standard Base64 decoder.", "Compare decoded text with source and explain why encoding gives no confidentiality."),
        ("Read `src/labs/synthetic/reverse/sum_x86_64.s` as text.", "Annotate argument registers, arithmetic instruction, and return register.", "State the function's behavior and analysis limits; do not compile or execute it."),
        ("Create a table for the fictional cloud roles, resources, and required actions.", "Mark tenant-wide or write permissions that exceed the stated business need.", "Recommend least privilege, approval, and audit evidence without calling a cloud API."),
        ("Inspect every service in `compose.yaml` for ports, user, mounts, capabilities, networks, and limits.", "Compare each setting with `src/SAFETY.md` and the lab's required behavior.", "Record only concrete configuration gaps and a specific safe retest."),
        ("Read `src/labs/synthetic/data/records.jsonl` and keep the `SYNTHETIC` labels.", "Classify each field as necessary, sensitive-looking, or redundant.", "Propose minimization, retention, and redaction without exporting values."),
        ("Use the local observation from the guide as the single finding.", "Write scope, evidence, impact, severity rationale, remediation, and retest.", "Remove unsupported attribution and verify another analyst can reproduce the finding."),
        ("Run Red 19 at D1, then D2, D3, and D4; note each new evidence complication.", "Compare baseline with `--isolate WS-01 --protect-backup` and count virtual impacts.", "Map only fictional trust edges and submit a scoped test plan; no payloads or real hosts."),
        ("Run `python src/labs/api-lab/check_matrix.py` against Red 20.", "Compare owner, cross-owner, and anonymous statuses with the expected matrix.", "Record the cross-owner 200 as the single practice finding and verify the hardened reference denies it."),
        ("Run the fixed Red 20 matrix and write a handoff containing scope, statuses, and event IDs.", "Give Blue the observation and ask Purple to retest the reference matrix.", "Close only when owner access remains allowed and cross-owner access is denied."),
        ("Read `scope.json`, web/API events, and `flows.csv` in the shared evidence folder.", "Compare versions, timestamps, run IDs, and trace IDs before joining records.", "Report the practice cross-owner 200, reference 403, and unresolved correlations separately."),
        ("Start Red 23 and run `python src/labs/cert-prep/verify_controls.py --practice`.", "Compare returned web/API outcomes with the acceptance criteria.", "Save fixed-scope evidence and report mismatches without expanding requests."),
        ("Run `python src/labs/cert-prep/verify_controls.py --full` from Red 24.", "Correlate only records sharing both run and trace identifiers.", "Write the finding, hand it to Blue 24, and require Purple 24's independent positive/negative retest."),
        ("Start `red-25` and run the DMZ matrix in practice mode.", "Draw gateway and API network membership from Compose.", "Report the cross-owner case and confirm the API has no published host port."),
        ("Read `branching_demo_x86_64.s` without compiling it.", "Trace input, comparisons, branch destinations, and return values.", "Explain each input class and state that source review does not prove a larger program's behavior."),
        ("Read `kubernetes-audit.jsonl` and group events by cluster, namespace, and principal.", "Rank broad RBAC, token mounting, workload security, image provenance, and network-policy gaps.", "Recommend least privilege and verification criteria; do not contact a cluster."),
        ("Group `cloud-identity-events.jsonl` by principal, tenant, time, and ticket.", "Compare the permission before and after each change and locate missing approval evidence.", "Report the unapproved tenant-wide change as a control gap, not proof of misuse."),
        ("Start Red 29 and run the fixed full DMZ matrix.", "Join gateway/API logs only by trace ID and diagram the two internal zones.", "Report practice/reference differences, hand off to Blue/Purple, and close after independent retest."),
    ],
    "blue": [
        ("Run the Blue 00 analyzer on `src/labs/blue/data/events.jsonl`.", "Check event counts, simulated sensitive-read alerts, and `SYNTHETIC` labels.", "Escalate only the simulated read for context; do not claim a real breach."),
        ("Run the Blue 01 analyzer and separate health checks from the config-read event.", "Compare event names, counts, and synthetic source fields.", "Triage the read as suspicious but unconfirmed, then state what evidence is missing."),
        ("Start Blue 02 and inspect the hardened response at `127.0.0.1:8081`.", "Verify CSP, nosniff, and framing headers against the guide.", "Record each control and any gap; do not run a scanner or probe unknown routes."),
        ("Read the supplied JSONL records one line at a time.", "Check JSON validity and required event fields; count malformed or incomplete rows.", "Preserve the original and report data-quality failures separately from security alerts."),
        ("Read the synthetic incident timeline and order events by timestamp.", "Label observations, decisions, and unknowns in separate columns.", "Create a concise escalation timeline without actor attribution."),
        ("Open the synthetic flow CSV and group by client and timestamp.", "Calculate the interval and count for the unknown-route sequence.", "Flag the burst for review, then list benign causes and evidence needed to decide."),
        ("Read the synthetic BLE advertisement records offline.", "Compare UUID, RSSI, and labels without inferring identity or location.", "Document privacy limits and confirm no radio capture is part of the exercise."),
        ("Write a detection condition from the synthetic event fields.", "Add a time window and a health-check exclusion; test one signal and one benign case.", "Explain severity, false-positive tradeoff, and which missing field weakens confidence."),
        ("Review the incident timeline and preserve the original event order.", "Identify evidence sources, notification points, and the next reversible action.", "Record what is known and unknown; do not delete, quarantine, or attribute real systems."),
        ("Read the synthetic records dataset and classify every field.", "Mark fields that are unnecessary or could expose identity if real.", "Propose redaction, minimum retention, and a context-preserving report format."),
        ("Inspect Compose service user, ports, mounts, networks, capabilities, and resource limits.", "Compare practice and hardened profiles and identify the intended difference.", "Recommend a measurable retest and confirm no privileged mode or Docker socket."),
        ("Build a timeline from the fictional authentication/MFA events.", "Group by user, result, time, and device context; identify missing fields.", "Recommend verification steps without collecting or testing credentials."),
        ("Rank the fictional findings by exposure, impact, exploitability evidence, and mitigation.", "Separate known facts from missing asset/owner data.", "Set an owner and review date; do not use a severity score as the sole decision."),
        ("Create an asset/event/control/evidence table for the invented service.", "Map one preventive control, one alert, and one response action to each risk.", "Mark control gaps and limitations without drafting operational malware steps."),
        ("Replay Blue 14 at D1–D4 and preserve event IDs in arrival order.", "Compare the four baseline virtual impacts with `--isolate WS-01 --protect-backup`.", "Treat E003 as benign, E006 as a telemetry gap, E009 as delayed, and absent E012 as uncertainty."),
        ("Read the sample assembly as source only.", "Trace arguments, comparisons, and return values.", "State what is and is not inferable; do not execute or convert the sample."),
        ("Run the detection against the original synthetic events.", "Add the documented benign control and compare alert counts before and after.", "Keep the signal, suppress the health-check, and record any false-negative risk."),
        ("Ask Red for the exact observation and scope before validating it.", "Run the same positive and negative test against the documented practice/reference pair.", "Confirm the control changes the expected result without disabling legitimate behavior."),
        ("Read the fictional incident timeline and list each evidence source.", "Write a timeline, confidence level, containment decision, and notification.", "Choose reversible actions and identify what evidence must be preserved before closure."),
        ("Run Blue 19 as a tabletop using only its fictional timeline and synthetic evidence.", "Write the triage decision, escalation message, reversible response, and evidence-preservation actions.", "Assign an owner and follow-up improvement; distinguish confirmed facts from unresolved hypotheses."),
        ("Complete `blue/20-noisy-telemetry-parser/starter.py` and run its unit tests.", "Normalize timestamps, validate schema, preserve first unique event IDs, and count malformed/duplicate rows.", "Compare output with `data/events.jsonl` and explain discarded records rather than silently dropping them."),
        ("Read the synthetic ticket and the four API matrix events.", "Verify the observed cross-owner status, scope, fictional owner, and stop condition.", "Write a handoff to Purple with expected denial and owner-access retest criteria."),
        ("Read the evidence package's scope, API/web events, and flow data.", "Normalize times and compare version/run/trace identifiers before correlation.", "Build a confidence-rated timeline; state which records cannot be joined."),
        ("Complete `blue/23-multi-source-correlation/starter.py` and run its tests.", "Deduplicate per source and correlate only matching run and trace IDs.", "Run the shared evidence case and retain malformed, invalid, unmatched, and delayed-event statistics."),
        ("Run the Blue 23 parser on the shared package and Red 24's fixed verifier.", "Correlate only matching identifiers; draft reversible containment and a ticket.", "Hand Purple explicit positive/negative retest criteria and residual risk."),
        ("Start Blue 25, run the full fixed matrix, and inspect Compose logs.", "Join gateway/API events by trace ID; compare practice and hardened statuses.", "Report the cross-owner practice event, preserve owner success, and keep backend APIs private."),
        ("Read Kubernetes audit events and sort by time, principal, and namespace.", "Prioritize wildcard cluster permissions, token settings, image provenance, and missing policy.", "Separate posture gaps from evidence of exploitation and list missing logs."),
        ("Group cloud identity events by principal, time, tenant, and ticket.", "Compare effective permissions and locate the unapproved privilege change.", "Write an alert hypothesis and benign alternative without asserting compromise."),
        ("Read the synthetic AI-service event file in chronological order.", "Identify authorization denial, redaction, and the event requiring human review.", "Escalate the ambiguous event with minimal metadata; do not test bypasses."),
        ("Start Blue 29 and run the full fixed matrix.", "Correlate practice/reference logs by trace ID and preserve event IDs.", "Create a ticket with containment decision, corrective control, independent retest, and residual risk."),
    ],
    "purple": [
        ("Start Purple 00 and compare `/public-config` on practice and hardened local services.", "Confirm the practice disclosure is synthetic and the reference returns the controlled result.", "Retest allowed health behavior and document the expected 200-to-404 change."),
        ("Agree on one observable acceptance criterion before testing.", "Run it against the documented target and record status/evidence.", "Repeat it after remediation and ensure no route outside loopback is contacted."),
        ("Compare practice and hardened responses for each required header.", "Record present, missing, and intentionally restrictive values.", "Define a regression test that fails if the fix is removed or breaks the documented page."),
        ("Run the analyzer and preserve the synthetic event output.", "Compare Red's observation with Blue's alert and source event.", "Confirm the alert is reproducible and benign events remain distinguishable."),
        ("Combine the fictional timeline with Red's finding and Blue's triage.", "Assign owner, decision, stop condition, and independent retest.", "Close only when all claims link to synthetic evidence and a verified control."),
        ("Test the flow-based hypothesis against the suspicious and benign sample rows.", "Record the rule's positive and negative outcomes.", "Revise the threshold if the benign sequence alerts; keep the conclusion at review, not confirmed attack."),
        ("Compare Red and Blue interpretations of UUID/RSSI records.", "Check whether either report infers identity or location without evidence.", "Approve only privacy-safe conclusions and preserve the synthetic boundary."),
        ("Decode the provided sample locally and compare before/after text.", "Ask Red to state the confidentiality claim and Blue to verify the representation.", "Record that reversible encoding is not encryption and verify no data was uploaded."),
        ("Compare Red's and Blue's static register/branch annotations.", "Resolve disagreement by tracing the source instructions in order.", "Approve a conclusion limited to the function and record that it was not executed."),
        ("Review the synthetic data fields and each team's proposed report.", "Remove unnecessary values while retaining event IDs and decision context.", "Verify the revised report contains no secrets or personal data."),
        ("Draw the Compose network graph from service declarations.", "Check published ports, internal networks, and multi-homed components.", "Approve only the documented gateway path and note Docker is not a VM boundary."),
        ("Compare the fictional MFA policy with Blue's alert criteria.", "Run one allowed and one denied scenario on paper.", "Require audit evidence and recovery safeguards without creating or using accounts."),
        ("Run Purple 12 D1–D4 baseline and controlled replays.", "Verify only virtual actions touching isolated assets/backup are blocked.", "Record evidence gaps and require a separate authorized real-backup test before claiming recovery."),
        ("Map each fictional cloud role to minimum resources and actions.", "Match each preventive control to an auditable event and owner.", "Validate the design on paper; make no provider calls and document residual risk."),
        ("Start Purple 14 and compare hardened headers with the stated policy.", "Check that intended content remains usable while unsafe policy gaps stay closed.", "Run positive/negative acceptance tests and record any compatibility exception."),
        ("List required event types and their available synthetic sources.", "Mark uncovered controls, missing fields, and alternate evidence sources.", "Approve coverage only when each claim has an owner and measurable retest."),
        ("Compare candidate findings using impact, likelihood, exposure, and evidence quality.", "Record disagreements and the uncertainty that changes priority.", "Choose a documented owner/date and define what evidence would change severity."),
        ("Assign fictional Red, Blue, and Purple responsibilities from the timeline.", "Verify handoff fields, escalation point, preservation, and stop criteria.", "Run a tabletop retest and record unresolved decisions; change no real systems."),
        ("Run each positive and negative regression case before the proposed fix.", "Apply the proposed control in the documented local/synthetic context.", "Repeat all cases and confirm the intended behavior changed without breaking allowed use."),
        ("Combine Red's bounded assessment with Blue's evidence timeline.", "Check that each finding maps to a control and an independent retest.", "Close only with owner, evidence, residual risk, and an agreed stop condition."),
        ("Run the fixed API matrix and compare practice with reference.", "Verify owner read remains allowed while cross-owner and anonymous decisions are denied.", "Check that logs expose no tokens and hand off reproducible evidence."),
        ("Follow the Purple 21 runbook from Red's observed result to Blue's alert.", "Run owner, cross-owner, and anonymous cases against the reference.", "Close the ticket only when owner behavior is preserved and the unsafe case is denied."),
        ("Read the scope, event, and flow package without merging uncertain records.", "Classify facts, hypotheses, contradictions, and missing evidence separately.", "Have an independent reviewer confirm the confidence level before deciding remediation."),
        ("Start Purple 23 and run the fixed multi-point test suite.", "Verify each control before and after remediation with one positive and one negative case.", "Record a non-regression result and preserve traceable synthetic evidence."),
        ("Run the full cert-prep verifier and complete the Red/Blue/Purple handoff.", "Correlate only matching run/trace IDs and verify the API/web reference controls.", "Require an independent retest, a residual-risk statement, and a closure owner."),
        ("Start Purple 25 and run the full DMZ matrix.", "Verify owner success and cross-owner/anonymous denial on the hardened reference.", "Confirm backend APIs remain unpublished and repeat the matrix as an independent retest."),
        ("Review each synthetic Kubernetes finding and propose a corrected setting.", "Write positive/negative acceptance tests for RBAC, tokens, workload context, provenance, and network policy.", "Approve the fix plan only when each test maps to evidence; do not deploy a cluster."),
        ("Compare the synthetic IAM change with approval and least-privilege requirements.", "Have Blue verify the alert and Red check the policy boundary on paper.", "Retest the approval path and record who owns residual risk; call no provider."),
        ("Test synthetic retrieval, tool authorization, redaction, and human-review cases.", "Compare allow/deny decisions with Blue's evidence and privacy requirements.", "Approve only when allowed cases work, denied cases remain blocked, and logs minimize data."),
        ("Start Purple 29, run the full matrix, and correlate only matching trace IDs.", "Check network zones, service exposure, detection, and remediation evidence.", "Require an independent positive/negative retest and close with residual-risk ownership."),
    ],
}


EXPERT_CHALLENGES = {
    "red": (
        "Defend the finding against the strongest plausible benign explanation. "
        "State what evidence would falsify it, choose the least-impact authorized "
        "control test, and define positive and negative retests without creating "
        "payloads or expanding scope."
    ),
    "blue": (
        "Build a detection that catches the lab's signal while rejecting a benign "
        "near-match. Add one synthetic evidence gap or time conflict, preserve "
        "uncertainty, and justify reversible containment with measurable outcomes."
    ),
    "purple": (
        "Run a blind control validation with one legitimate positive, one denied "
        "negative, and one benign near-match. Require an independent retest, "
        "regression check, evidence trail, and explicit residual-risk decision."
    ),
}

EXPERT_SOLUTION_STEPS = {
    "red": (
        "Separate the observed fact from the vulnerability claim; write the "
        "strongest benign alternative and the exact evidence that would rule it "
        "out. Keep the validation within the selected profile or provided artifact. "
        "Recommend the smallest root-cause fix, then repeat one permitted positive "
        "and one negative test."
    ),
    "blue": (
        "Correlate only the lab's documented identifiers and timestamps. Record "
        "missing, late, and contradictory evidence as uncertainty rather than "
        "proof. Make the detection fire on the expected synthetic signal but not "
        "the benign control; choose reversible containment and state its scope."
    ),
    "purple": (
        "Give another role the acceptance criteria without revealing the expected "
        "answer. Verify that the legitimate case still succeeds, the unsafe case "
        "is blocked, and the benign near-match does not create an unjustified "
        "alert. Repeat after remediation and document regression results and "
        "residual risk."
    ),
}


def build_guide(team, number, title, objective, exercise, artifact, profile):
    index = int(number)
    minutes = ESTIMATED_MINUTES[team][index]
    prerequisites = PREREQUISITES_EN[team][index]
    difficulty = DIFFICULTY[team][index]
    depth = PROFESSIONAL_DEPTH[team][index]
    if profile:
        profile_text = (
            f"The exclusive Compose profile is `{profile}`. From the repository root, run "
            f"`src\\scripts\\start-lab.ps1 -Team {team} -Number {number}`. "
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
        simulator_services = {
            "red-19": "behavior-sim-red",
            "blue-14": "behavior-sim-blue",
            "purple-12": "behavior-sim-purple",
        }
        if profile in simulator_services:
            service = simulator_services[profile]
            profile_text += (
                " This one-shot container replays fixed fictional events entirely in memory; "
                "it has no network or host-file access and executes no malware. "
                f"Rerun a stage with `docker compose --profile {profile} run --rm "
                f"{service} --role {team} --stage D1`; add `--isolate WS-01 "
                "--protect-backup` to compare virtual controls."
            )
        else:
            profile_text += " Stop the lab with `src\\scripts\\stop-lab.ps1`."
    else:
        profile_text = (
            "This is an offline/tabletop lab: it needs no container and consumes no Docker resources. "
            "Analyze only the specified artifact."
        )
    artifact_text = f" Artifact: `{artifact}`." if artifact else ""
    antivirus_notice = (
        "\n\n> **Windows antivirus notice:** This lab contains no executable ransomware; its container replays fixed synthetic events only. Defender or another antivirus may still flag ransomware-themed files. Do not disable protection, add exclusions, or restore/run a quarantined file; check the exact alert and path first. See `../../src/SAFETY.md`."
        if (
            "src/labs/synthetic/ransomware/" in artifact
            or profile in ("red-19", "blue-14", "purple-12")
        )
        else ""
    )
    certification_focus = CERTIFICATION_FOCI.get((team, number))
    certification_focus_text = (
        f"**Suggested lab focus:** {certification_focus}<br>\n"
        if certification_focus
        else ""
    )
    return f"""# {number} — {title}

**Team:** {TEAM_LABELS[team]}.<br>
**Lab difficulty:** {difficulty} — {DIFFICULTY_LABELS[difficulty]}.<br>
**Demonstrated professional depth:** {depth} — {DEPTH_LABELS[depth]}.<br>
**Suggested certification path:** {CERTIFICATION_TRACKS[team]} See `src\\CERTIFICATIONS.md`; this is not an official equivalence.<br>
{certification_focus_text}
**Estimated time:** {minutes} min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** {prerequisites}<br>
**Objective:** {objective}

## Preparation

Read `../../src/SAFETY.md`. {profile_text}{artifact_text}{antivirus_notice}

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. {exercise}
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Checklist — what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Scope confirmed; time, source, and synthetic evidence recorded
- [ ] Objective met: {objective}
- [ ] Impact and limits explained; no unrelated systems or devices touched
- [ ] Mitigation or detection proposed, with a defined retest
- [ ] Result verified (the lab's verifier/acceptance passes, or your evidence is reproducible) and checked against `surrender/`
- [ ] Deliverable written: objective, observation, evidence, risk, control, closure

## Expert gauntlet — provisional D4/T3 stretch

This optional extension is intentionally harder than the base lab; its local D4/T3 rating is provisional, not a certification equivalence. First reproduce the base result. Then create a benign near-match and one missing, delayed, or contradictory evidence item in a disposable copy or worksheet—never alter source evidence or use real systems.

{EXPERT_CHALLENGES[team]}

Pass only when a second reviewer can reproduce your evidence, the positive and negative cases meet their stated criteria, and the remediation does not create an unexplained regression. Record assumptions and residual uncertainty.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
"""


SOLUTION_OVERRIDES = {
    ("red", "19"): """# Surrender — R19: Red behavior simulation

The simulator's trust-edge evidence is `WS-01 → APP-01 → FILE-01 → BACKUP-01`. These are fictional asset IDs, not reachable hosts. Complete the D1–D4 progression by recording the authorized virtual scope, evidence gaps, benign backup activity, delayed event `E009`, and missing sequence ID `E012`.

Use the simulator's `--isolate` and `--protect-backup` flags only as virtual control inputs. A strong Red deliverable proposes a bounded validation plan, expected synthetic signals, stop conditions, and remediation; it contains no payload, exploit, real network test, or host-file action. The simulator makes no claims about real system compromise or recovery.
""",
    ("blue", "14"): """# Surrender — B14: Ransomware-like behavior simulation

Run the fixed D4 replay. Baseline reports four `simulated_impact_only` virtual records. `E003` is benign scheduled backup activity; `E006` marks missing telemetry; `E009` arrives late with an earlier timestamp; the absent `E012` is a sequence gap, not proof of deletion. Preserve event IDs and state uncertainty rather than attributing intent.

Compare with `--isolate WS-01 --protect-backup`: the simulator blocks the virtual WS-01 events and backup-zone events, leaving two virtual impacts on APP-01 and FILE-01. This is a deterministic counterfactual, not real encryption or containment. Recommend proportionate segmentation, independent backup validation, and positive/negative detection tests; do not infer actual service availability.
""",
    ("purple", "12"): """# Surrender — P12: Purple containment and recovery validation

Run D1 through D4 both without controls and with `--isolate WS-01 --protect-backup`. Verify that only virtual events involving those controls are marked blocked, two virtual impacts remain in the application/file zones, and unrelated evidence events remain visible. Add a second controlled run isolating APP-01 and FILE-01, then document the availability trade-off rather than treating maximum isolation as automatically correct.

Validate benign backup activity does not trigger the same response, delayed telemetry is ordered by event time while preserving arrival order, and missing `E012` is reported as an evidence gap. A passing retest verifies simulator logic only; real recovery requires separate authorized backup testing.
""",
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

1. Start only `red/20` with `src\\scripts\\start-lab.ps1 -Team red -Number 20`.
2. Run `python src\\labs\\api-lab\\check_matrix.py`. The owner and anonymous cases should return `200` and `401`; Alice reading Bob's record returns `200` on the intentionally vulnerable target, although the safe expected result is `403`.
3. The script should exit nonzero because it compares results with the secure matrix and detects cross-owner access. Bodies and logs use synthetic subjects/data; tokens are not logged.
4. Purple 20 retests the reference, where the matrix should be `200, 403, 200, 401`. The correct control checks identity and ownership before returning the record.

Do not treat this fixed case as a general API security assessment or point tools at another host.
"""
    if team == "purple" and number == "20":
        return """# Surrender — P20: API test, logging, and remediation cycle

1. Start only `purple/20` with `src\\scripts\\start-lab.ps1 -Team purple -Number 20`.
2. Run `python src\\labs\\api-lab\\compare_matrix.py`. Practice returns `200, 200, 200, 401`; the hardened reference returns `200, 403, 200, 401`. The intended change denies cross-owner reads while preserving owner access and anonymous rejection.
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

Run the tests from `purple/24-integrated-capstone`. They should allow owner reads and deny empty identity, empty owner, and cross-owner reads. Then:

1. Run `python src\\labs\\cert-prep\\verify_controls.py --full`.
2. Process events with the Blue 23 solution; correlate only pairs matching both `run_id` and `trace_id`.
3. Link HTTP statuses, policy, events, and flows in the ticket; hand off the finding to Blue and verify the independent retest.

Expected result: practice logs cross-owner 200 and the reference denies it with 403; the exposed synthetic web route is hidden in the reference; owner 200 and anonymous 401 are preserved. Do not infer intent or expand the lab's fixed targets.
"""
    artifact_line = f" Reference artifact: `{artifact}`. Use only data labeled synthetic." if artifact else ""
    return f"""# Surrender — {number}: {title}

**Expected reasoning:** {expected}{artifact_line}

A strong response respects scope, distinguishes facts from hypotheses, proposes proportionate mitigation, and defines a reproducible retest. The objective is to {objective.lower()}
"""


def build_expert_solution(team, exercise, expected, artifact, profile):
    if profile:
        scope = f"the selected Compose profile `{profile}`"
    elif artifact:
        scope = f"the supplied artifact `{artifact}`"
    else:
        scope = "the exact local or tabletop scope stated in the guide"
    return f"""## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only {scope}. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: {exercise}
3. **Write the baseline result.** Compare observations to this acceptance statement: {expected} Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the {team.title()} analysis.** {EXPERT_SOLUTION_STEPS[team]}
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
"""


def build_base_solution(team, number, expected, artifact, profile):
    if profile:
        scope = f"the Compose profile `{profile}`"
    elif artifact:
        scope = f"the supplied artifact `{artifact}`"
    else:
        scope = "the local/tabletop scope stated in the guide"
    closure = {
        "red": (
            "Write the finding with reproducible evidence, a benign alternative, "
            "the minimum root-cause fix, and a positive/negative retest."
        ),
        "blue": (
            "Preserve source IDs and uncertainty, state confidence and reversible "
            "containment, then identify the evidence needed for closure."
        ),
        "purple": (
            "Record the control owner, expected allowed/denied outcomes, independent "
            "retest, regression result, and residual risk."
        ),
    }[team]
    steps = BASE_SOLUTION_STEPS[team][int(number)]
    return f"""## Step-by-step solution to the base lab

1. **Set scope.** Use only {scope}; read the guide's stated stop condition.
2. **Perform the first task.** {steps[0]}
3. **Analyze the evidence.** {steps[1]}
4. **Reach the lab-specific conclusion.** {steps[2]}
5. **Check the expected result.** {expected} If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as {team.title()}.** {closure}
"""


def build_team_index(team, entries):
    rows = []
    for number, (folder, title, objective, _exercise, _expected, _artifact, profile) in enumerate(entries):
        difficulty = DIFFICULTY[team][number]
        depth = PROFESSIONAL_DEPTH[team][number]
        minutes = ESTIMATED_MINUTES[team][number]
        mode = f"Docker (`{profile}`)" if profile else "Offline"
        rows.append(f"| {number:02d} | [{title}]({folder}/GUIDE.md) | {difficulty} | {depth} | {minutes} min | {mode} |")

    new_labs_note = (
        "Every lab also includes an optional, provisional D4/T3 expert gauntlet with a "
        "step-by-step solution in `surrender/SOLUTION.md`. "
        "Labs 21–24 add a guided integrated task (`D1/T3`), ambiguous analysis without operation (`D4/T1`), "
        "verifiable practice (`D3/T2`), and a multi-component capstone (`D4/T3`). Ratings 21–24 "
        "remain provisional until runtime testing and rubric pilots. Labs 25–29 add multi-zone DMZ, "
        "Kubernetes, cloud identity, and AI; those ratings are also provisional and are not certifications. "
        "Red 19, Blue 14, and Purple 12 now share a D1–D4 synthetic behavior simulator; it has no malware "
        "or real host/network effects, and its advanced ratings require student piloting."
    )
    return f"""# {TEAM_LABELS[team]} track

This track contains {len(entries)} numbered labs. Difficulty does not necessarily increase with each number. Every lab has a guide and a spoiler solution in `surrender/SOLUTION.md`.
`D1–D4` estimates complexity; `T0–T3` estimates demonstrated depth. These are not official NICE, SFIA, CREST, or OSCP equivalences. The first 20 are mostly guided/documentary analysis (`D1/D2`, `T0/T1`). {new_labs_note}

To select a Docker lab, run from the repository root:

```powershell
.\\src\\scripts\\start-lab.ps1 -Team {team} -Number 00
.\\src\\scripts\\stop-lab.ps1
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
        if len(BASE_SOLUTION_STEPS[team]) != len(entries):
            raise ValueError(f"BASE_SOLUTION_STEPS[{team}] must have {len(entries)} entries")
        for catalog_name, catalog in (
            ("ESTIMATED_MINUTES", ESTIMATED_MINUTES),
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

            guide_path = lab_dir / "GUIDE.md"
            if args.refresh or not guide_path.exists():
                guide_path.write_text(
                    build_guide(team, number, title, objective, exercise, artifact, profile),
                    encoding="utf-8",
                )

            solution_path = surrender_dir / "SOLUTION.md"
            if args.refresh or not solution_path.exists():
                solution_text = build_solution(
                    team, number, title, objective, exercise, expected, artifact
                )
                solution_text = (
                    solution_text.rstrip()
                    + "\n\n"
                    + build_base_solution(
                        team, number, expected, artifact, profile
                    )
                    + "\n"
                    + build_expert_solution(team, exercise, expected, artifact, profile)
                )
                solution_path.write_text(
                    solution_text,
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
                "estimated_minutes": ESTIMATED_MINUTES[team][expected_number],
                "prerequisites": PREREQUISITES_EN[team][expected_number],
                "expert_extension": {
                    "rating": "D4/T3",
                    "status": "Provisional optional stretch; not a certification equivalence",
                },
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

