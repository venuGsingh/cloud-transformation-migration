"""Risk-based migration wave prioritization using dependency depth and criticality."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def assign_wave(workload: dict) -> int:
    """Assign wave 1 (pilot/low-risk) through wave 3 (mission-critical/coupled)."""
    deps = len(workload.get("dependencies", []))
    critical = workload.get("business_critical", False)
    if not critical and deps <= 1:
        return 1
    if critical and deps >= 3:
        return 3
    return 2


def plan_waves(workloads: list[dict]) -> dict[str, list[str]]:
    """Group workload names into ordered migration waves."""
    waves: dict[str, list[str]] = {"Wave-1-Pilot": [], "Wave-2-Core": [], "Wave-3-Critical": []}
    mapping = {1: "Wave-1-Pilot", 2: "Wave-2-Core", 3: "Wave-3-Critical"}
    for wl in workloads:
        waves[mapping[assign_wave(wl)]].append(f"{wl['id']} ({wl['name']})")
    return waves


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate migration waves.")
    parser.add_argument("--inventory", required=True, help="Path to workload inventory JSON")
    args = parser.parse_args()

    workloads = json.loads(Path(args.inventory).read_text(encoding="utf-8"))
    print(json.dumps(plan_waves(workloads), indent=2))


if __name__ == "__main__":
    main()
