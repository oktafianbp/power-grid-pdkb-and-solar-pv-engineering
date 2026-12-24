"""IEEE 1366 reliability analyzer for PT PLN 20 kV PDKB live-line maintenance (Window A standardized)."""

import csv
from pathlib import Path

WINDOW_A_MONTHS = ("Jan 2024", "Mar 2024", "Apr 2024", "May 2024", "Jun 2024")
DISCREPANCY_STATUS = "UNVERIFIED_PENDING_LEDGER"


def compute_saidi_reduction_pct(without_pdkb: float, with_pdkb: float) -> float:
    if without_pdkb <= 0:
        return 0.0
    return round(((without_pdkb - with_pdkb) / without_pdkb) * 100.0, 2)


def compute_saifi_reduction_pct(without_pdkb: float, with_pdkb: float) -> float:
    if without_pdkb <= 0:
        return 0.0
    return round(((without_pdkb - with_pdkb) / without_pdkb) * 100.0, 2)


def load_pdkb_ledger(csv_path: Path) -> list[dict]:
    with open(csv_path, "r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def summarize_pdkb_performance(csv_path: Path) -> dict:
    """Compute Window A (Jan + Mar-Jun, 5 complete baseline months) aggregate SAIDI and SAIFI reductions.

    Methodology notes:
    - February lacks a complete SAIDI baseline (saidi_without_pdkb_min is empty) and is excluded
      from both SAIDI and SAIFI Window A aggregates so both indices use one uniform window.
    - Cumulative kWh totals and operation counts remain marked UNVERIFIED_PENDING_LEDGER until reconciled
      against the signed physical internship ledger (90.000 kWh discrepancy between monthly CSV
      rows and legacy hardcoded summary).
    """
    rows = load_pdkb_ledger(csv_path)
    window_a_rows = [
        r for r in rows
        if r["saidi_without_pdkb_min"].strip() and "?" not in r["saidi_with_pdkb_min"]
    ]

    saidi_wo_sum = round(sum(float(r["saidi_without_pdkb_min"]) for r in window_a_rows), 2)
    saidi_w_sum = round(sum(float(r["saidi_with_pdkb_min"]) for r in window_a_rows), 2)
    saifi_wo_sum = round(sum(float(r["saifi_without_pdkb_count"]) for r in window_a_rows), 2)
    saifi_w_sum = round(sum(float(r["saifi_with_pdkb_count"]) for r in window_a_rows), 2)

    monthly_saidi_drops = [
        compute_saidi_reduction_pct(float(r["saidi_without_pdkb_min"]), float(r["saidi_with_pdkb_min"]))
        for r in window_a_rows
    ]
    monthly_saifi_drops = [
        compute_saifi_reduction_pct(float(r["saifi_without_pdkb_count"]), float(r["saifi_with_pdkb_count"]))
        for r in window_a_rows
    ]

    return {
        "months_recorded": len(rows),
        "window_a_months_count": len(window_a_rows),
        "window_a_months": [r.get("month_2024") or r.get("month", "") for r in window_a_rows],
        "excluded_incomplete_months": [r.get("month_2024") or r.get("month", "") for r in rows if r not in window_a_rows],
        "window_a_saidi_without_sum_min": saidi_wo_sum,
        "window_a_saidi_with_sum_min": saidi_w_sum,
        "window_a_saidi_reduction_pct": compute_saidi_reduction_pct(saidi_wo_sum, saidi_w_sum),
        "window_a_saifi_without_sum": saifi_wo_sum,
        "window_a_saifi_with_sum": saifi_w_sum,
        "window_a_saifi_reduction_pct": compute_saifi_reduction_pct(saifi_wo_sum, saifi_w_sum),
        "peak_monthly_saidi_reduction_pct": max(monthly_saidi_drops),
        "peak_monthly_saifi_reduction_pct": max(monthly_saifi_drops),
        "cumulative_kwh_status": DISCREPANCY_STATUS,
        "operation_count_status": DISCREPANCY_STATUS,
    }
