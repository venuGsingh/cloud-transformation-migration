# Cutover & Rollback Decision Matrix

| Trigger Condition | Threshold | Automated Action | Owner |
| :--- | :--- | :--- | :--- |
| Error Rate Spike (HTTP 5xx) | `> 1.5%` for 5 min | Shift Traffic Manager / ALB weight back to Blue | SRE Lead |
| P99 API Latency Regression | `> 2x` baseline | Pause Canary progression & inspect DB pool | Cloud Architect |
| Replication / RPO Lag | `> 5 minutes` | Abort DNS switch & keep on-prem active | DB Reliability |
| Post-Cutover Smoke Failure | Any critical test fail | Execute DNS TTL reversion & state restore | Migration Lead |
