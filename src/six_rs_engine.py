"""Automated 6Rs migration strategy decision engine and readiness scorer."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def recommend_strategy(workload: dict) -> dict:
    """Determine optimal 6Rs migration strategy and readiness score (0-100)."""
    if workload.get("end_of_life") and not workload.get("business_critical"):
        return {"strategy": "Retire", "readiness_score": 95, "pattern": "Decommission"}
    if workload.get("compliance_pinned"):
        return {"strategy": "Retain", "readiness_score": 40, "pattern": "Hybrid-Link"}
    if workload.get("saas_alternative_approved"):
        return {"strategy": "Repurchase", "readiness_score": 85, "pattern": "SaaS-Cutover"}

    container_ready = workload.get("container_ready", False)
    paas_compatible = workload.get("paas_compatible", False)
    modernization_budget = workload.get("modernization_budget", False)

    if container_ready and modernization_budget:
        strategy = "Refactor"
        pattern = "Canary-AKS-EKS"
        score = 88
    elif paas_compatible:
        strategy = "Replatform"
        pattern = "Blue-Green-PaaS"
        score = 90
    else:
        strategy = "Rehost"
        pattern = "Replication-Cutover"
        score = 82

    dependency_penalty = min(len(workload.get("dependencies", [])) * 4, 20)
    return {
        "strategy": strategy,
        "readiness_score": max(score - dependency_penalty, 10),
        "pattern": pattern,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run 6Rs migration decision engine.")
    parser.add_argument("--inventory", required=True, help="Path to workload inventory JSON")
    args = parser.parse_args()

    workloads = json.loads(Path(args.inventory).read_text(encoding="utf-8"))
    results = []
    for wl in workloads:
        decision = recommend_strategy(wl)
        results.append({"id": wl["id"], "name": wl["name"], **decision})

    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
