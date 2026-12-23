import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ieee1366_pdkb_analyzer import (  # noqa: E402
    DISCREPANCY_STATUS,
    compute_saidi_reduction_pct,
    compute_saifi_reduction_pct,
    summarize_pdkb_performance,
)
from offgrid_pv_sizer import (  # noqa: E402
    compute_relative_cost_diff_pct,
    estimate_night_energy_wh,
    summarize_exploratory_sizing,
)


class PowerAndSolarVerificationTests(unittest.TestCase):
    def test_pdkb_window_a_reliability_metrics(self):
        summary = summarize_pdkb_performance(ROOT / "data" / "pln_20kv_pdkb_2024.csv")
        self.assertEqual(summary["months_recorded"], 6)
        self.assertEqual(summary["window_a_months_count"], 5)
        self.assertEqual(summary["excluded_incomplete_months"], ["February"])
        self.assertAlmostEqual(summary["window_a_saidi_without_sum_min"], 98.75, places=2)
        self.assertAlmostEqual(summary["window_a_saidi_with_sum_min"], 45.97, places=2)
        self.assertAlmostEqual(summary["window_a_saidi_reduction_pct"], 53.45, places=2)
        self.assertAlmostEqual(summary["window_a_saifi_without_sum"], 7.15, places=2)
        self.assertAlmostEqual(summary["window_a_saifi_with_sum"], 2.26, places=2)
        self.assertAlmostEqual(summary["window_a_saifi_reduction_pct"], 68.39, places=2)
        self.assertEqual(summary["peak_monthly_saidi_reduction_pct"], 61.71)
        self.assertEqual(summary["peak_monthly_saifi_reduction_pct"], 72.46)
        self.assertEqual(summary["cumulative_kwh_status"], DISCREPANCY_STATUS)
        self.assertEqual(summary["operation_count_status"], DISCREPANCY_STATUS)

    def test_monthly_saidi_saifi_helpers(self):
        self.assertEqual(compute_saidi_reduction_pct(14.00, 5.36), 61.71)
        self.assertEqual(compute_saifi_reduction_pct(1.38, 0.38), 72.46)

    def test_exploratory_offgrid_solar_sizer(self):
        self.assertEqual(compute_relative_cost_diff_pct(500000.0, 1000000.0), 50.0)
        wh = estimate_night_energy_wh(led_power_w=15.0, nightly_hours=11.5, system_efficiency=0.85)
        self.assertAlmostEqual(wh, 202.94, places=2)
        site = summarize_exploratory_sizing(point_count=6, led_power_w=15.0, nightly_hours=11.5)
        self.assertEqual(site["evidence_level"], "simulation")
        self.assertEqual(site["point_count"], 6)
        self.assertAlmostEqual(site["total_nightly_wh"], 1217.64, places=2)


if __name__ == "__main__":
    unittest.main()
