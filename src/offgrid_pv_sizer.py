"""Off-grid 600 W solar PV street lighting economics and sizing verifier (JUPAMU DOI 10.66031/jupamu.v1i3.297)."""


def compute_capex_savings_pct(solar_unit_idr: float, conventional_unit_idr: float) -> float:
    if conventional_unit_idr <= 0:
        return 0.0
    return round(((conventional_unit_idr - solar_unit_idr) / conventional_unit_idr) * 100.0, 1)


def summarize_installation(
    pole_count: int = 6,
    panel_wp_per_pole: int = 100,
    solar_unit_idr: float = 253000.0,
    conventional_unit_idr: float = 2036000.0,
) -> dict:
    total_wp = pole_count * panel_wp_per_pole
    total_solar_idr = pole_count * solar_unit_idr
    total_conv_idr = pole_count * conventional_unit_idr
    return {
        "pole_count": pole_count,
        "total_array_wp": total_wp,
        "savings_pct": compute_capex_savings_pct(solar_unit_idr, conventional_unit_idr),
        "total_solar_idr": round(total_solar_idr, 2),
        "total_conventional_idr": round(total_conv_idr, 2),
        "net_capex_saved_idr": round(total_conv_idr - total_solar_idr, 2),
    }
