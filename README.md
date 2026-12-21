<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
  <img alt="20 kV Power Grid PDKB Reliability & 600 W Off-Grid Solar PV Suite" src="assets/header-light.svg" width="880">
</picture>

# 20 kV Power Grid PDKB Reliability & 600 W Off-Grid Solar PV Engineering

[![Power Grid & Solar PV Verification CI](https://github.com/oktafianbp/power-grid-pdkb-and-solar-pv-engineering/actions/workflows/ci.yml/badge.svg)](https://github.com/oktafianbp/power-grid-pdkb-and-solar-pv-engineering/actions/workflows/ci.yml)
[![Interactive Explorer](https://img.shields.io/badge/Interactive_Explorer-oktafianbp.github.io-0B5D4E)](https://oktafianbp.github.io/twin/)

**Medium-Voltage Utility Reliability Modeling & Peer-Reviewed Off-Grid Solar PV Commissioning**  
Author: **Oktafian Bayu Prakosa, S.T.** ([2.5D Digital Twin (/twin/)](https://oktafianbp.github.io/twin/) · [Case Study](https://oktafianbp.github.io/projects/pln-20kv-pdkb/) · [Zero-Login Lab 01](https://oktafianbp.github.io/labs/01-pln-20kv-pdkb-solar-lcoe/) · [MADR ADRs](docs/adr/) · [LinkedIn](https://linkedin.com/in/oktafianbp))  
References: **IEEE 1366** (`SAIDI/SAIFI`), **JUPAMU Vol. 1 No. 3 (May 2026)** DOI [`10.66031/jupamu.v1i3.297`](https://doi.org/10.66031/jupamu.v1i3.297)

---

## 1. PT PLN (Persero) 20 kV Distribution & PDKB Live-Line Reliability Study

During field engineering duty at **PT PLN (Persero)** (`Oct 2024 - Nov 2024`), field inspections covered energized 20 kV distribution transformers, medium-voltage cables, `PMT` circuit breakers, `LBS/DS` switching gear, and protection relays under strict K3 protocols with **zero incidents** and **zero outages during PEPARNAS national standby**.

Using the 3-phase energy conservation relation `E_safe = sqrt(3) * V * I * cos(phi) * t` (`20 kV` line-to-line, `PF 0.85`, `90 - 96 A` feeder load), the signed management-approved report evaluated **347 live-line (PDKB) maintenance jobs** across a **regional 20 kV distribution network**:

* **Monthly SAIDI Reduction:** **`> 55%` average reduction** (peaking in June at `5.36` vs. `14.00 min/customer`)
* **Monthly SAIFI Reduction:** **`68%` average reduction** (reaching `0.38` vs. `1.38 interruptions/customer` in June)
* **Signed 6-Month Preserved Output:** **`18,143.197 kWh`** preserved over Jan-Jun 2024 (~`15.78 tCO2e` Scope-2 JAMALI emissions avoided)

![20 kV Distribution SAIDI Comparison Chart](docs/saidi_comparison_2024.svg)

*Interactive explorer:* [Inspect monthly SAIDI/SAIFI & Solar CAPEX interactively](https://oktafianbp.github.io/twin/) · [Detailed K3 & dataset note](docs/20kv_switchgear_k3_sop_summary.md)

---

## 2. 600 W Off-Grid LiFePO4 Solar PV Street Lighting (Peer-Reviewed JUPAMU 2026)

Led a 5-member engineering team commissioning six **100 Wp (600 W total)** off-grid Solar PV + IoT street lights with **128-LED** fixtures, **LiFePO4** battery storage, and **LDR** dusk-to-dawn automation at RTH Cingkrang, Desa Wisata Tepus, Gunung Kidul (`Jan - Feb 2025`):

| Geospatial Deployment Map (6 Poles) | Commissioned 600 W Solar Street Light Pole |
| :---: | :---: |
| ![Geospatial Site Map of 6 Solar Poles](assets/p6_site_map_gunungkidul.jpg) | ![Commissioned Solar PV Pole and Engineering Team](assets/p7_commissioned_solar_pole.jpg) |

| Metric | Solar PV + IoT System | Conventional Grid-Wired | Verified Outcome |
| :--- | :--- | :--- | :--- |
| **Capital Cost per Pole** | **Rp 253,000** | Rp 2,036,000 | **87.6% capital cost savings** across 6 poles |
| **Autonomous Nightly Runtime** | **11 - 12 hrs/night** (LDR) | Grid-dependent | Zero monthly utility bill |
| **Battery Reserve** | **20 - 36 hr LiFePO4** | None during outage | Continuous public illumination |
| **Peer-Reviewed Publication** | JUPAMU Vol. 1 No. 3 (May 2026) | [Journal Article](https://jurnal.ihsancahayapustaka.id/index.php/jupamu/article/view/297) | DOI [`10.66031/jupamu.v1i3.297`](https://doi.org/10.66031/jupamu.v1i3.297) |

---

## 3. Repository Structure & Verification

```text
power-grid-pdkb-and-solar-pv-engineering/
├── .github/workflows/ci.yml
├── assets/
│   ├── p6_site_map_gunungkidul.jpg
│   └── p7_commissioned_solar_pole.jpg
├── data/
│   ├── jupamu_600w_solar_sizing.csv
│   └── pln_20kv_pdkb_2024.csv
├── docs/
│   ├── 20kv_switchgear_k3_sop_summary.md
│   └── saidi_comparison_2024.svg
├── src/
│   ├── ieee1366_pdkb_analyzer.py
│   └── offgrid_pv_sizer.py
├── tests/
│   └── test_power_and_solar_metrics.py
├── LICENSE
└── README.md
```

Run automated verification locally:

```bash
python -m unittest discover -s tests -v
```

## License

Released under the [MIT License](LICENSE). Copyright (c) 2026 Oktafian Bayu Prakosa, S.T.

---

## Architecture Overview

```mermaid
flowchart LR
  PLN["20 kV Feeder Data<br/>(347 PDKB Jobs)"] --> IEEE["IEEE 1366 Analyzer<br/>SAIDI / SAIFI &amp; Energy"]
  SOL["Solar PV + LiFePO4<br/>Sizing CSV"] --> SIZER["Off-Grid PV Sizer<br/>(6 x 100 Wp Lights)"]
  IEEE --> OUT["18,143.197 kWh Preserved"]
  SIZER --> OUT2["87.6% CAPEX Reduction (JUPAMU)"]
```

## Interactive Google Colab Computational Lab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/power-grid-pdkb-and-solar-pv-engineering/blob/main/notebooks/01_ieee1366_pdkb_and_pvlib_solar_lcoe.ipynb)

* **Notebook:** [`notebooks/01_ieee1366_pdkb_and_pvlib_solar_lcoe.ipynb`](notebooks/01_ieee1366_pdkb_and_pvlib_solar_lcoe.ipynb) (`pandapower` 20 kV load-flow + IEC 60909 fault study, IEEE 1366 PDKB Scope-2 ESG audit, `pvlib` clear-sky yield & 25,000-trial LCOE Monte Carlo with zero-install interactive `#@param` sliders).
* **Exported 300 DPI Vector Plot:** [`docs/colab_01_pdkb_pvlib_lcoe.svg`](docs/colab_01_pdkb_pvlib_lcoe.svg)

## Governance, Decisions & Dual-Forge Mirror

* **Architecture Decision Record:** [ADR 0001](docs/adr/0001-architecture.md)
* **Security & Changelog:** [SECURITY.md](SECURITY.md) | [CHANGELOG.md](CHANGELOG.md)
* **GitLab Dual-Forge Profile:** [gitlab.com/oktafianbp](https://gitlab.com/oktafianbp) (automated push sync via `.github/workflows/mirror-gitlab.yml`)

<!-- DIATAXIS_V7_START -->
---

## 4. Documentation Map (Diataxis)

### Tutorial (Quickstart)

1. Execute `python -m unittest discover -s tests -v` to check IEEE 1366 SAIDI/SAIFI & `18,143.197 kWh` figures.
2. Run [Colab 01](https://colab.research.google.com/github/oktafianbp/power-grid-pdkb-and-solar-pv-engineering/blob/main/notebooks/01_ieee1366_pdkb_and_pvlib_solar_lcoe.ipynb) for `pandapower` 20 kV load-flow & `pvlib` 25,000-trial LCOE simulation.
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/power-grid-pdkb-and-solar-pv-engineering/blob/main/notebooks/01_ieee1366_pdkb_and_pvlib_solar_lcoe.ipynb)

### How-To Guides

- Inspect `docs/pdkb_metrics.json` to trace monthly PDKB SAIDI/SAIFI reductions and preserved energy across the regional 20 kV network.
- Adjust `E_safe = sqrt(3) * V * I * cos(phi) * t` parameters interactively in the Colab notebook.

### Reference

- [C4 Model Architecture Diagram](docs/c4_architecture.svg)
- `docs/pdkb_metrics.json` & JUPAMU DOI [`10.66031/jupamu.v1i3.297`](https://doi.org/10.66031/jupamu.v1i3.297)
![C4 Model Architecture](docs/c4_architecture.svg)

### Explanation

Combining utility-scale 20 kV live-line maintenance telemetry with off-grid 600 Wp LiFePO4 community street lighting demonstrates how CAPEX reduction (-87.6%) and SAIDI avoidance both serve grid resilience.
<!-- DIATAXIS_V7_END -->
