# ADR-0002: Community-Service Solar LED Lighting Study Scope Correction (Retrospective ADR)

- **Status:** Superseded / Corrected (Retrospective ADR, 2026-12-22)
- **Original Date:** 2026-05-15
- **Live Reference:** [Project Case Study](https://oktafianbp.github.io/projects/kkn-rth-cingkrang-solar/) | [JUPAMU DOI](https://doi.org/10.66031/jupamu.v1i3.297)

## Context
Earlier documentation for the RTH Cingkrang, Gunung Kidul community-service solar LED study overstated system sizing and comparative economic savings by citing inconsistent unit ratings and treating a manual solar-system cost comparison from the paper as a utility overhead-line extension comparison.

## Decision
1. Adopt the verified, evidence-bounded summary across all public channels:
   > Co-authored a community-service study on six solar-powered LED lighting points at RTH Cingkrang, Gunung Kidul. Over about one week of testing, the lamps ran roughly 11 to 12 hours per night, and less on overcast days (JUPAMU 1(3), DOI 10.66031/jupamu.v1i3.297).
2. Withdraw unverified panel wattage, battery chemistry/autonomy ratings, installed IoT claims, and comparative cost-savings percentages from public documentation and CI fixtures.
3. Preserve this ADR filename to avoid broken external links while recording the audit correction transparently.

## Consequences
Public claims stay 100% aligned with verifiable field observations in `JUPAMU Vol. 1 No. 3` (`DOI 10.66031/jupamu.v1i3.297`), while `src/offgrid_pv_sizer.py` serves purely as a generic exploratory sizing simulator.
