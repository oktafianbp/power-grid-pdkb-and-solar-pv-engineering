"""Generic off-grid solar LED lighting sizing and exploratory CAPEX comparator.

Field reference note (JUPAMU 1(3), DOI 10.66031/jupamu.v1i3.297):
Co-authored community-service study on six solar-powered LED lighting points at
RTH Cingkrang, Gunung Kidul. Over about one week of testing, the lamps ran
roughly 11 to 12 h per night, and less on overcast days. Economic comparison
functions below are generic parameterized models (simulation / exploratory only).
"""


def compute_relative_cost_diff_pct(option_a_idr: float, option_b_idr: float) -> float:
    """Compute percentage difference of option A relative to reference option B."""
    if option_b_idr <= 0:
        return 0.0
    return round(((option_b_idr - option_a_idr) / option_b_idr) * 100.0, 1)


def estimate_night_energy_wh(led_power_w: float, nightly_hours: float, system_efficiency: float = 0.85) -> float:
    """Estimate nightly battery energy demand (Wh) for dusk-to-dawn LED lighting."""
    if led_power_w <= 0 or nightly_hours <= 0 or system_efficiency <= 0:
        return 0.0
    return round((led_power_w * nightly_hours) / system_efficiency, 2)


def summarize_exploratory_sizing(
    point_count: int = 6,
    led_power_w: float = 15.0,
    nightly_hours: float = 11.5,
    autonomy_nights: float = 2.0,
    system_efficiency: float = 0.85,
) -> dict:
    """Return exploratory (simulated) battery and PV array sizing for user-specified inputs."""
    nightly_wh_per_point = estimate_night_energy_wh(led_power_w, nightly_hours, system_efficiency)
    total_nightly_wh = round(nightly_wh_per_point * point_count, 2)
    recommended_battery_wh_per_point = round((nightly_wh_per_point * autonomy_nights) / 0.8, 2)
    return {
        "evidence_level": "simulation",
        "point_count": point_count,
        "led_power_w": led_power_w,
        "nightly_hours": nightly_hours,
        "nightly_wh_per_point": nightly_wh_per_point,
        "total_nightly_wh": total_nightly_wh,
        "recommended_battery_wh_per_point_80pct_dod": recommended_battery_wh_per_point,
    }
