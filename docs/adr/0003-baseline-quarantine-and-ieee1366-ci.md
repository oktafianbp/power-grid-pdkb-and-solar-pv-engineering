# ADR-0003: Incomplete Utility Baseline Row Quarantine & Reproducible IEEE 1366 CI Pipeline

- **Status:** Accepted
- **Date:** 2026-12-05
- **Live Interactive Proof:** [Lab 01 Power Grid Report](https://oktafianbp.github.io/labs/01-pln-20kv-pdkb-solar-lcoe/)

## Context
Historical PT PLN utility distribution operations outage spreadsheets contained some feeder log rows with incomplete duration timestamps alongside verified PDKB live-line jobs across `895,550 - regional network` customers.

## Decision
1. Isolate and exclude incomplete historical baseline rows explicitly in Python validation scripts rather than extrapolating synthetic outage durations.
2. Enforce automated CI regression checks confirming `347` PDKB jobs, `18,143.197 kWh` saved, `> 55%` SAIDI reduction, and `68%` SAIFI reduction against signed summary bounds.

## Alternatives Rejected
- Silent mean-imputation of missing baseline outage rows (risks overstated reliability deltas).

## Consequences
100% transparent auditability for hiring managers and utility engineers inspecting IEEE 1366 calculations.
