import argparse
import json


STAGES = ("D1", "D2", "D3", "D4")
ASSETS = ("WS-01", "APP-01", "FILE-01", "BACKUP-01")

ROLE_TASKS = {
    "red": (
        "Map the fictional trust boundaries and propose a scoped control-validation "
        "plan. Do not write or run payloads."
    ),
    "blue": (
        "Correlate the synthetic timeline, distinguish benign activity from "
        "signals, and choose virtual containment controls."
    ),
    "purple": (
        "Compare baseline and controlled runs; verify which virtual actions "
        "are blocked and document the isolation trade-offs."
    ),
}

EVENTS = (
    {
        "event_id": "E001",
        "stage": "D1",
        "timestamp": "2026-11-04T09:00:00Z",
        "asset": "WS-01",
        "kind": "synthetic_alert",
        "detail": "Fictional endpoint reports an unusual process-tree pattern.",
    },
    {
        "event_id": "E002",
        "stage": "D1",
        "timestamp": "2026-11-04T09:01:00Z",
        "asset": "WS-01",
        "kind": "virtual_file_impact",
        "target": "SIMULATED:/users/demo/document-01",
        "detail": "A virtual record is marked as affected; no file is opened or changed.",
    },
    {
        "event_id": "E003",
        "stage": "D2",
        "timestamp": "2026-11-04T09:02:00Z",
        "asset": "APP-01",
        "kind": "benign_backup_activity",
        "detail": "A scheduled synthetic backup job creates expected background events.",
    },
    {
        "event_id": "E004",
        "stage": "D2",
        "timestamp": "2026-11-04T09:03:00Z",
        "source": "WS-01",
        "target": "APP-01",
        "kind": "virtual_contact",
        "detail": "A fictional trust-edge event appears in the supplied scenario.",
    },
    {
        "event_id": "E005",
        "stage": "D2",
        "timestamp": "2026-11-04T09:04:00Z",
        "asset": "APP-01",
        "kind": "virtual_file_impact",
        "target": "SIMULATED:/app/demo/record-02",
        "detail": "A second virtual record is marked as affected.",
    },
    {
        "event_id": "E006",
        "stage": "D3",
        "timestamp": "2026-11-04T09:05:00Z",
        "asset": "APP-01",
        "kind": "telemetry_gap",
        "detail": "One expected endpoint interval is absent from the synthetic package.",
    },
    {
        "event_id": "E007",
        "stage": "D3",
        "timestamp": "2026-11-04T09:06:00Z",
        "source": "APP-01",
        "target": "FILE-01",
        "kind": "virtual_contact",
        "detail": "A second fictional trust-edge event appears.",
    },
    {
        "event_id": "E008",
        "stage": "D3",
        "timestamp": "2026-11-04T09:07:00Z",
        "asset": "FILE-01",
        "kind": "virtual_file_impact",
        "target": "SIMULATED:/share/demo/record-03",
        "detail": "A third virtual record is marked as affected.",
    },
    {
        "event_id": "E009",
        "stage": "D3",
        "timestamp": "2026-11-04T09:02:30Z",
        "asset": "WS-01",
        "kind": "late_telemetry",
        "detail": "A delayed synthetic event has a timestamp earlier than its arrival order.",
    },
    {
        "event_id": "E010",
        "stage": "D4",
        "timestamp": "2026-11-04T09:08:00Z",
        "source": "FILE-01",
        "target": "BACKUP-01",
        "kind": "virtual_contact",
        "detail": "A fictional trust-edge event targets the recovery zone.",
    },
    {
        "event_id": "E011",
        "stage": "D4",
        "timestamp": "2026-11-04T09:09:00Z",
        "asset": "BACKUP-01",
        "kind": "recovery_evidence_gap",
        "detail": "The last known-good recovery point is not independently verified.",
    },
    {
        "event_id": "E013",
        "stage": "D4",
        "timestamp": "2026-11-04T09:10:00Z",
        "asset": "BACKUP-01",
        "kind": "virtual_file_impact",
        "target": "SIMULATED:/backup/demo/snapshot-04",
        "detail": "A virtual backup record is marked as affected.",
    },
)


def simulate(role, stage, isolated_assets=(), protect_backup=False):
    if role not in ROLE_TASKS:
        raise ValueError(f"Unknown role: {role}")
    if stage not in STAGES:
        raise ValueError(f"Unknown stage: {stage}")

    isolated = set(isolated_assets)
    unknown_assets = isolated.difference(ASSETS)
    if unknown_assets:
        raise ValueError(f"Unknown virtual asset(s): {', '.join(sorted(unknown_assets))}")

    stage_limit = STAGES.index(stage)
    results = []
    for event in EVENTS:
        if STAGES.index(event["stage"]) > stage_limit:
            continue

        result = dict(event)
        result["label"] = "SYNTHETIC"
        kind = event["kind"]
        affected_assets = {
            value for key, value in event.items()
            if key in ("asset", "source", "target") and value in ASSETS
        }
        backup_control_applies = protect_backup and "BACKUP-01" in affected_assets
        isolation_applies = bool(affected_assets.intersection(isolated))

        if kind in ("virtual_contact", "virtual_file_impact"):
            if isolation_applies or backup_control_applies:
                result["virtual_decision"] = "blocked_by_simulated_control"
            elif kind == "virtual_contact":
                result["virtual_decision"] = "simulated_contact_only"
            else:
                result["virtual_decision"] = "simulated_impact_only"
        else:
            result["virtual_decision"] = "analysis_event"
        results.append(result)

    summary = {
        "events": len(results),
        "virtual_impacts": sum(
            event["virtual_decision"] == "simulated_impact_only" for event in results
        ),
        "blocked_actions": sum(
            event["virtual_decision"] == "blocked_by_simulated_control"
            for event in results
        ),
        "assets_not_isolated": sorted(set(ASSETS).difference(isolated)),
    }
    return {
        "label": "SYNTHETIC",
        "role": role,
        "stage": stage,
        "task": ROLE_TASKS[role],
        "safety": {
            "simulation_only": True,
            "network_access": False,
            "host_file_access": False,
            "disk_writes": False,
            "encryption": False,
            "child_processes": False,
        },
        "controls": {
            "isolated_virtual_assets": sorted(isolated),
            "virtual_backup_protection": protect_backup,
        },
        "events": results,
        "summary": summary,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Replay a fixed, in-memory synthetic incident scenario."
    )
    parser.add_argument("--role", choices=tuple(ROLE_TASKS), required=True)
    parser.add_argument("--stage", choices=STAGES, default="D4")
    parser.add_argument(
        "--isolate",
        action="append",
        choices=ASSETS,
        default=[],
        metavar="VIRTUAL_ASSET",
        help="Apply a simulated isolation control to a fictional asset.",
    )
    parser.add_argument(
        "--protect-backup",
        action="store_true",
        help="Apply a simulated immutable-backup control.",
    )
    args = parser.parse_args()
    report = simulate(args.role, args.stage, args.isolate, args.protect_backup)
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
