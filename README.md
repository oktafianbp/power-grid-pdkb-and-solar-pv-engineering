<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
  <img alt="20 kV Power Grid PDKB Reliability and Community Solar LED Study" src="assets/header-light.svg" width="880">
</picture>

# 20 kV Power Grid PDKB Reliability & Community Solar LED Study Suite

[![Power Grid & Solar PV Verification CI](https://github.com/oktafianbp/power-grid-pdkb-and-solar-pv-engineering/actions/workflows/ci.yml/badge.svg)](https://github.com/oktafianbp/power-grid-pdkb-and-solar-pv-engineering/actions/workflows/ci.yml)
[![Interactive Explorer](https://img.shields.io/badge/Interactive_Explorer-oktafianbp.github.io-0B5D4E)](https://oktafianbp.github.io/twin/)

**Medium-Voltage Utility Reliability Analysis (Window A) & Co-Authored Community Solar LED Field Study**
Author: **Oktafian Bayu Prakosa, S.T.** ([20 kV PDKB Case Study](https://oktafianbp.github.io/projects/pln-20kv-pdkb/) · [RTH Cingkrang Solar Case Study](https://oktafianbp.github.io/projects/kkn-rth-cingkrang-solar/) · [3D PBR Digital Twin (/twin/)](https://oktafianbp.github.io/twin/) · [Lab 01 Report](https://oktafianbp.github.io/labs/01-pln-20kv-pdkb-solar-lcoe/) · [Retrospective ADRs](docs/adr/) · [LinkedIn](https://linkedin.com/in/oktafianbp))
References: **IEEE 1366** (`SAIDI/SAIFI`), **JUPAMU Vol. 1 No. 3 (May 2026)** DOI [`10.66031/jupamu.v1i3.297`](https://doi.org/10.66031/jupamu.v1i3.297)

---

## 1. Executive Overview

This repository pairs two power-distribution studies with reproducible Python verification:

1. **PT PLN (Persero) 20 kV Distribution & PDKB Live-Line Reliability (`Oct - Nov 2024`):** Field inspections of energized 20 kV distribution transformers, medium-voltage cables, `PMT` circuit breakers, `LBS/DS` switching gear, and protection relays with **0 HSE/K3 incidents** and **0 outages** on assigned feeders during PEPARNAS XVII standby. Monthly IEEE 1366 reliability indices are evaluated strictly over **Window A** (`January + March-June`, 5 complete baseline months), showing **`-53.4%` SAIDI** and **`-68.4%` SAIFI** reductions.
2. **Community-Service Solar LED Lighting Study (`Jan - Feb 2025`, JUPAMU 1(3)):** Co-authored a community-service study on six solar-powered LED lighting points at RTH Cingkrang, Gunung Kidul. Over about one week of testing, the lamps ran roughly 11 to 12 hours per night, and less on overcast days (JUPAMU 1(3), DOI 10.66031/jupamu.v1i3.297).

---

## 2. Evidence-Tier Verification Matrix

| Engineering Metric / Study Output | Evidence Tier | Verified Value & Methodology Scope |
| :--- | :---: | :--- |
| **Window A SAIDI Reduction (PT PLN 20 kV)** | **Field / Automated CI** | **`-53.4%`** (`98.75 -> 45.97 min/customer`, exact `-53.45%`) across `Jan + Mar-Jun` (5 complete months; `Feb` quarantined due to missing baseline) |
| **Window A SAIFI Reduction (PT PLN 20 kV)** | **Field / Automated CI** | **`-68.4%`** (`7.15 -> 2.26 interruptions/customer`, exact `-68.39%`) over the identical Window A 5-month boundary |
| **HSE/K3 & PEPARNAS XVII Standby** | **Field** | **`0` HSE/K3 incidents** and **`0` outages** on assigned 20 kV feeders |
| **RTH Cingkrang Solar LED Field Study** | **Publication / Field** | 6 solar-powered LED points tested ~1 week; roughly `11 to 12 h` per night, shorter on overcast days (`JUPAMU 1(3)`, DOI `10.66031/jupamu.v1i3.297`) |
| **Exploratory PV Sizer & 25k LCOE Lab** | **Simulation** | `src/offgrid_pv_sizer.py` and `notebooks/01_ieee1366_pdkb_and_pvlib_solar_lcoe.ipynb` provide generic parameterized simulations (separate from JUPAMU field hardware claims) |
| **Cumulative kWh / Operation Counts** | **Withheld (`UNVERIFIED_PENDING_LEDGER`)** | Withheld from fixed public headlines pending physical signed internship ledger page-by-page reconciliation |

---

## 3. Arc42 / C4 Architecture & Field Visuals

```mermaid
flowchart LR
  PLN["20 kV Monthly CSV<br/>Window A (5 Complete Months)"] --> IEEE["IEEE 1366 Analyzer<br/>src/ieee1366_pdkb_analyzer.py"]
  SOL["Exploratory Inputs<br/>(Simulation Only)"] --> SIZER["Off-Grid LED Sizer<br/>src/offgrid_pv_sizer.py"]
  IEEE --> OUT["-53.4% SAIDI | -68.4% SAIFI | 0 HSE/K3"]
  SIZER --> OUT2["Nightly Wh &amp; Autonomy Simulator"]
```

![C4 Model Architecture](docs/c4_architecture.svg)

![20 kV Distribution SAIDI Comparison Chart](docs/saidi_comparison_2024.svg)

| Geospatial Site Map (RTH Cingkrang, 6 Lighting Points) | Commissioned Community Solar LED Pole |
| :---: | :---: |
| ![Geospatial Site Map of 6 Solar Poles](assets/p6_site_map_gunungkidul.jpg) | ![Commissioned Solar LED Pole and Team](assets/p7_commissioned_solar_pole.jpg) |

---

## 4. Retrospective Architecture Decision Records (MADR v4.0)

* [ADR-0001 (Retrospective)](docs/adr/0001-architecture.md): Separating verified IEEE 1366 Window A field aggregates from exploratory off-grid solar LED sizing simulations.
* [ADR-0002 (Superseded / Corrected Retrospective)](docs/adr/): Audit correction aligning RTH Cingkrang lighting claims strictly with verified JUPAMU 1(3) field observations.
* [ADR-0003 (Retrospective)](docs/adr/0003-baseline-quarantine-and-ieee1366-ci.md): Quarantining incomplete February baseline rows and enforcing uniform Window A CI assertions.

---

## 5. Known Limitations & Audit Boundaries

1. **February Baseline Quarantine:** `February` lacks a complete `saidi_without_pdkb_min` baseline in `data/pln_20kv_pdkb_2024.csv`. Rather than imputing missing outage minutes, `src/ieee1366_pdkb_analyzer.py` excludes `February` from both SAIDI and SAIFI so both indices report over the exact same 5-month **Window A**.
2. **Withheld Unreconciled Totals (`UNVERIFIED_PENDING_LEDGER`):** Cumulative preserved-energy kWh totals and aggregate operation counts are explicitly flagged `UNVERIFIED_PENDING_LEDGER` in `docs/pdkb_metrics.json` and CI tests until reconciled directly against the physical signed internship report.
3. **JUPAMU 1(3) Scope Boundary:** Because the published community-service paper contains conflicting unit hardware specs and compares against a manual solar kit rather than utility line extension, only the directly verified 6-point, ~1-week, `11 to 12 h/night` (shorter on overcast days) observation is reported as field evidence.

---

## 6. Documentation Map (Diataxis) & Local Verification

### Tutorial (Quickstart)

1. Run the verification suite locally:
   ```bash
   python -m unittest discover -s tests -v
   ```
2. Open [Colab Lab 01](https://colab.research.google.com/github/oktafianbp/power-grid-pdkb-and-solar-pv-engineering/blob/main/notebooks/01_ieee1366_pdkb_and_pvlib_solar_lcoe.ipynb) for `pandapower` 20 kV load-flow and exploratory `pvlib` simulation.

### How-To Guides

* Inspect [`docs/pdkb_metrics.json`](docs/pdkb_metrics.json) and [`data/pln_20kv_pdkb_2024.csv`](data/pln_20kv_pdkb_2024.csv) to audit exact Window A sums (`98.75 -> 45.97` SAIDI; `7.15 -> 2.26` SAIFI).
* Use `src/offgrid_pv_sizer.py` strictly as a parameterized simulation helper for exploratory battery autonomy studies.

### Reference

* [`docs/20kv_switchgear_k3_sop_summary.md`](docs/20kv_switchgear_k3_sop_summary.md) · [`data/jupamu_600w_solar_sizing.csv`](data/jupamu_600w_solar_sizing.csv) · [`docs/colab_01_pdkb_pvlib_lcoe.svg`](docs/colab_01_pdkb_pvlib_lcoe.svg)
* Live Case Studies: [PT PLN 20 kV PDKB](https://oktafianbp.github.io/projects/pln-20kv-pdkb/) · [RTH Cingkrang Solar Study](https://oktafianbp.github.io/projects/kkn-rth-cingkrang-solar/)
* [SECURITY.md](SECURITY.md) · [CHANGELOG.md](CHANGELOG.md) · [GitLab Mirror](https://gitlab.com/oktafianbp)

### Explanation

Transparently quarantining incomplete utility baseline rows and separating verified field observations from exploratory simulations ensures every public reliability figure can be audited directly from source data.

## License

Released under the [MIT License](LICENSE). Copyright (c) 2026 Oktafian Bayu Prakosa, S.T.
