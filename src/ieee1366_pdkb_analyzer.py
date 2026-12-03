"""IEEE 1366 reliability and live-line (PDKB) 20 kV preserved energy analyzer."""

import csv
import math
from pathlib import Path

OFFICIAL_SIGNED_6M_TOTAL_KWH = 18143.197
OFFICIAL_SIGNED_6M_REVENUE_IDR = 20566420.53
OFFICIAL_PDKB_JOB_COUNT = 347


def compute_three_phase_energy_kwh(
    line_voltage_kv: float,
    line_current_a: float,
    power_factor: float,
    duration_hours: float,
) -> float:
    """Calculate preserved 3-phase energy via E_safe = sqrt(3) * V * I * cos(phi) * t."""
    power_kw = math.sqrt(3.0) * line_voltage_kv * line_current_a * power_factor
    return round(power_kw * duration_hours, 3)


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
    rows = load_pdkb_ledger(csv_path)
    saidi_drops = []
    saifi_drops = []
    row_kwh_sum = 0.0
    row_idr_sum = 0.0

    for row in rows:
        row_kwh_sum += float(row["energy_preserved_kwh"])
        row_idr_sum += float(row["revenue_preserved_idr"])
        saifi_drops.append(
            compute_saifi_reduction_pct(
                float(row["saifi_without_pdkb_count"]),
                float(row["saifi_with_pdkb_count"]),
            )
        )
        wo_saidi = row["saidi_without_pdkb_min"].strip()
        w_saidi = row["saidi_with_pdkb_min"].strip()
        if wo_saidi and "?" not in w_saidi:
            saidi_drops.append(compute_saidi_reduction_pct(float(wo_saidi), float(w_saidi)))

    avg_saidi_drop = round(sum(saidi_drops) / len(saidi_drops), 2)
    peak_saidi_drop = max(saidi_drops)
    avg_saifi_drop = round(sum(saifi_drops) / len(saifi_drops), 2)
    peak_saifi_drop = max(saifi_drops)
    return {
        "months_recorded": len(rows),
        "pdkb_job_points": OFFICIAL_PDKB_JOB_COUNT,
        "peak_customers_served": max(int(r["customers_served"]) for r in rows),
        "avg_saidi_reduction_pct": avg_saidi_drop,
        "peak_saidi_reduction_pct": peak_saidi_drop,
        "avg_saifi_reduction_pct": avg_saifi_drop,
        "peak_saifi_reduction_pct": peak_saifi_drop,
        "monthly_rows_kwh_sum": round(row_kwh_sum, 3),
        "monthly_rows_idr_sum": round(row_idr_sum, 2),
        "official_signed_6m_kwh": OFFICIAL_SIGNED_6M_TOTAL_KWH,
        "official_signed_6m_idr": OFFICIAL_SIGNED_6M_REVENUE_IDR,
    }
