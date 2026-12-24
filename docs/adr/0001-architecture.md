# ADR-0001: Deterministic IEEE 1366 Window A Reliability & Exploratory Solar Sizing (Retrospective ADR)

- **Status:** Accepted (Retrospective ADR, updated 2026-12-22)
- **Owner:** Oktafian Bayu Prakosa, S.T.

## Context & Decision

Separate verified field reliability aggregates from exploratory sizing calculations:

1. Compute 20 kV PDKB SAIDI (`-53.4%`) and SAIFI (`-68.4%`) strictly over **Window A** (`Jan + Mar-Jun`, 5 complete baseline months) in `src/ieee1366_pdkb_analyzer.py`, quarantining incomplete baseline rows (`February`) and withholding unreconciled cumulative kWh / operation totals (`UNVERIFIED_PENDING_LEDGER`).
2. Keep `src/offgrid_pv_sizer.py` strictly labeled as a parameterized exploratory `simulation` model separate from the co-authored JUPAMU 1(3) field lighting observations (`11 to 12 h` per night over roughly one week of testing).

## Consequences

Every metric published in CI and portfolio views is traceable to raw CSV inputs or explicitly tagged as simulation.
