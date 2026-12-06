# ADR 0001: Deterministic IEEE 1366 Energy Preservation & Off-Grid Autonomy Modeling

* **Status:** Accepted (2026-12-06)
* **Owner:** Oktafian Bayu Prakosa, S.T.

## Context & Decision

Verify both utility live-line interruption avoidance (E_safe = sqrt(3)*V*I*cos(phi)*t) and off-grid LiFePO4 20-36 hr autonomy sizing via reproducible Python analyzers backed by signed CSV tables.

## Consequences

Every field metric matches published institutional and JUPAMU 2026 figures with zero rounding ambiguity.
