# Cloud Transformation & Migration Factory

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Migration Factory](https://img.shields.io/badge/6Rs_Engine-Automated-00D2FF?style=for-the-badge&logo=icloud&logoColor=white)](#)
[![RTO / RPO](https://img.shields.io/badge/RTO_%2F_RPO-Validated-10B981?style=for-the-badge&logo=checkmarx&logoColor=white)](#)

Enterprise Cloud Migration Factory providing automated discovery scoring, a **6Rs Strategy Decision Engine** (Rehost, Replatform, Refactor, Repurchase, Retire, Retain), dependency-aware wave prioritization, blue-green & canary cutover orchestration, rollback decision matrices, and post-migration RTO/RPO benchmarking.

---

## Migration Factory Workflow

```mermaid
flowchart LR
    DISC["Workload Discovery & Dependency Graph"] --> SCORE["Readiness & Compatibility Scorer"]
    SCORE --> SIXR["6Rs Strategy Decision Engine"]
    SIXR --> WAVE["Risk-Based Wave Prioritization"]
    WAVE --> TEST["Dry-Run & Hybrid Staging"]
    TEST --> CUT["Blue-Green / Canary Cutover"]
    CUT --> VAL["RTO / RPO & Latency Validator"]
    VAL -->|"SLA Breach"| RB["Automated Rollback Matrix"]
    VAL -->|"SLA Met"| PROD["Production Sign-Off"]
```

---

## Repository Structure

```text
cloud-transformation-migration/
├── src/
│   ├── six_rs_engine.py             # Automated 6Rs strategy & readiness scoring engine
│   ├── wave_planner.py              # Dependency-aware migration wave prioritization
│   └── rto_rpo_validator.py         # Post-cutover RTO/RPO & latency SLA validator
├── sample_data/
│   └── workload_inventory.json      # Enterprise multi-tier workload sample dataset
├── runbooks/
│   └── cutover_and_rollback_matrix.md
├── .gitignore
└── README.md
```

---

## Quick Start

```bash
# 1. Classify workloads using the 6Rs decision engine
python3 src/six_rs_engine.py --inventory sample_data/workload_inventory.json

# 2. Generate risk-based migration waves
python3 src/wave_planner.py --inventory sample_data/workload_inventory.json

# 3. Validate post-migration RTO/RPO compliance
python3 src/rto_rpo_validator.py --rto-target 15 --rto-actual 11 --rpo-target 5 --rpo-actual 3
```

---

> **Author:** Venu Gopal · [GitHub](https://github.com/venuGsingh) · [LinkedIn](https://www.linkedin.com/in/venu-gopal-4335a1aa/)
