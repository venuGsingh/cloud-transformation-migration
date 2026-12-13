"""Validate post-migration RTO/RPO SLAs and cutover sign-off criteria."""

from __future__ import annotations

import argparse
import json


def validate_sla(rto_target: int, rto_actual: int, rpo_target: int, rpo_actual: int) -> dict:
    """Return SLA compliance report and rollback trigger decision."""
    rto_ok = rto_actual <= rto_target
    rpo_ok = rpo_actual <= rpo_target
    passed = rto_ok and rpo_ok
    return {
        "rto_target_min": rto_target,
        "rto_actual_min": rto_actual,
        "rto_compliant": rto_ok,
        "rpo_target_min": rpo_target,
        "rpo_actual_min": rpo_actual,
        "rpo_compliant": rpo_ok,
        "cutover_decision": "SIGN_OFF" if passed else "TRIGGER_ROLLBACK",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate RTO/RPO post-migration SLA.")
    parser.add_argument("--rto-target", type=int, required=True)
    parser.add_argument("--rto-actual", type=int, required=True)
    parser.add_argument("--rpo-target", type=int, required=True)
    parser.add_argument("--rpo-actual", type=int, required=True)
    args = parser.parse_args()

    report = validate_sla(args.rto_target, args.rto_actual, args.rpo_target, args.rpo_actual)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
