# 20 kV Distribution Fieldwork & K3 Safety Scope

**Host Utility:** PT PLN (Persero) (Central Java Regional 20 kV Network)
**Period:** October 2024 - November 2024 (Academic Internship Report Approved January 2025)

## Inspected & Maintained 20 kV Assets
- **Distribution Transformers:** Oil level, bushing integrity, earthing continuity, and load balancing diagnostics.
- **Medium-Voltage (20 kV) Overhead & Underground Cables:** Visual conductor clearance, insulator flashover prevention, and termination inspections.
- **Switching & Protection Gear:** Circuit Breakers (`PMT`), Load Break Switches (`LBS`), Disconnecting Switches (`DS`), and protection relay readiness.
- **National Event Reliability Duty (PEPARNAS XVII Standby):** Sustained **0 outages** across assigned feeders and **0 HSE/K3 safety incidents**.

## Data Transparency Note on Window A Reliability Ledger
The CSV ledger in `data/pln_20kv_pdkb_2024.csv` stores the anonymized monthly reliability rows (`January` through `June 2024`) with commercial tariff, revenue, and customer-count columns omitted for utility confidentiality. Because `February` lacks a complete `saidi_without_pdkb_min` baseline, `src/ieee1366_pdkb_analyzer.py` evaluates both SAIDI and SAIFI strictly over **Window A** (`January + March-June`, 5 complete months):

- **Window A SAIDI Reduction:** `-53.4%` (`98.75` down to `45.97 min/customer`, exact `-53.45%`)
- **Window A SAIFI Reduction:** `-68.4%` (`7.15` down to `2.26 interruptions/customer`, exact `-68.39%`)
- **Safety Record:** `0` HSE/K3 incidents

Cumulative preserved-energy totals and aggregate operation counts are explicitly flagged `UNVERIFIED_PENDING_LEDGER` in CI and withheld from fixed public headline claims until reconciled page-by-page against the physical signed internship ledger.
