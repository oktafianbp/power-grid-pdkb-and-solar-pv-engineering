# ADR-0003: Incomplete Utility Baseline Row Quarantine & Window A IEEE 1366 CI Pipeline (Retrospective ADR)

- **Status:** Accepted (Retrospective ADR, updated 2026-12-22)
- **Date:** 2026-12-05
- **Live Reference:** [Lab 01 Power Grid Report](https://oktafianbp.github.io/labs/01-pln-20kv-pdkb-solar-lcoe/)

## Context
Historical PT PLN utility distribution operations tables included an incomplete February baseline (`saidi_without_pdkb_min` absent) and a discrepancy between unweighted monthly energy sums and legacy summary totals.

## Decision
1. Quarantine incomplete rows (`February`) explicitly in `src/ieee1366_pdkb_analyzer.py` so both SAIDI and SAIFI evaluate over the identical 5-month **Window A** (`January + March-June`).
2. Enforce automated CI regression checks confirming Window A reductions of **`-53.4%` SAIDI** (`98.75 -> 45.97 min/customer`, `-53.45%` exact) and **`-68.4%` SAIFI** (`7.15 -> 2.26 interruptions/customer`, `-68.39%` exact) with `0` HSE/K3 incidents.
3. Flag cumulative kWh totals and operation counts as `UNVERIFIED_PENDING_LEDGER` until reconciled against the physical signed internship ledger.

## Alternatives Rejected
- Silent mean-imputation of missing baseline rows or reporting mismatched SAIDI/SAIFI windows.

## Consequences
Full audit transparency for utility engineers reviewing IEEE 1366 calculations in CI.
