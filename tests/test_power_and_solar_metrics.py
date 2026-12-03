import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ieee1366_pdkb_analyzer import (  # noqa: E402
    OFFICIAL_PDKB_JOB_COUNT,
    OFFICIAL_SIGNED_6M_REVENUE_IDR,
    OFFICIAL_SIGNED_6M_TOTAL_KWH,
    compute_saidi_reduction_pct,
    compute_saifi_reduction_pct,
    compute_three_phase_energy_kwh,
    summarize_pdkb_performance,
)
from offgrid_pv_sizer import compute_capex_savings_pct, summarize_installation  # noqa: E402


class PowerAndSolarVerificationTests(unittest.TestCase):
    def test_pdkb_signed_ledger_metrics(self):
        summary = summarize_pdkb_performance(ROOT / "data" / "pln_up3_surakarta_pdkb_2024.csv")
        self.assertEqual(summary["months_recorded"], 6)
        self.assertEqual(summary["pdkb_job_points"], OFFICIAL_PDKB_JOB_COUNT)
        self.assertEqual(summary["peak_customers_served"], 908834)
        self.assertEqual(summary["avg_saidi_reduction_pct"], 54.71)
        self.assertEqual(summary["peak_saidi_reduction_pct"], 61.71)
        self.assertGreater(summary["avg_saifi_reduction_pct"], 68.0)
        self.assertAlmostEqual(summary["official_signed_6m_kwh"], OFFICIAL_SIGNED_6M_TOTAL_KWH, places=3)
        self.assertAlmostEqual(summary["official_signed_6m_idr"], OFFICIAL_SIGNED_6M_REVENUE_IDR, places=2)

    def test_three_phase_preserved_energy_formula(self):
        # 20 kV feeder, 90 A line current, PF 0.85, 1.0 h intervention
        kwh_1h = compute_three_phase_energy_kwh(20.0, 90.0, 0.85, 1.0)
        self.assertAlmostEqual(kwh_1h, 2650.038, places=3)
        self.assertEqual(compute_saidi_reduction_pct(14.00, 5.36), 61.71)
        self.assertEqual(compute_saifi_reduction_pct(1.38, 0.38), 72.46)

    def test_jupamu_600w_solar_pv_savings(self):
        self.assertEqual(compute_capex_savings_pct(253000.0, 2036000.0), 87.6)
        site = summarize_installation(pole_count=6, panel_wp_per_pole=100)
        self.assertEqual(site["total_array_wp"], 600)
        self.assertEqual(site["savings_pct"], 87.6)
        self.assertEqual(site["net_capex_saved_idr"], 10698000.0)


if __name__ == "__main__":
    unittest.main()
