"""Static candidate screen, not a simulation or a hardware selection.

Source: Seiko Instruments MS621FE manufacturer specification, accessed
2026-12-15: https://www.sii.co.jp/en/me/datasheets/ms-rechargeable/ms621fe/
Reference: d89e5b6b8858efd05d82f062f6a22b371e86182b,
configs/qst_stor_0002_escape_routes.json and thermal_geometry_ranges.json.
Constants intentionally preserve this historical comparison, not future configs.
"""
import json
import math


def witness():
    diameter_mm, height_mm = 6.8, 2.1
    core_mm = 8.0
    nominal_v, capacity_mAh, continuous_mA = 3.0, 5.5, 0.25
    optimistic_v = 3.3  # upper specified charge voltage; not loaded voltage
    cell_mass_mg = 230.0
    core_m = math.pi * 0.008**3 / 6 * 1800
    shell_m = math.pi * (0.010**3 - 0.008**3) / 6 * 1200
    reference_mass_mg = (core_m + shell_m) * 1e6
    body_enclosing_mm = math.hypot(diameter_mm, height_mm)
    nominal_mWh = nominal_v * capacity_mAh
    optimistic_power_mW = optimistic_v * continuous_mA
    mean_base_mW = 1.0 + 0.25 * (4.0 - 1.0)
    return {
        "body_enclosing_diameter_mm": body_enclosing_mm,
        "ideal_radial_clearance_mm": (core_mm - body_enclosing_mm) / 2,
        "nominal_energy_proxy_mWh": nominal_mWh,
        "nominal_capacity_fraction_of_250mWh": nominal_mWh / 250,
        "reference_mass_mg": reference_mass_mg,
        "remaining_mass_after_pcm_and_cell_mg": 0.5 * reference_mass_mg - cell_mass_mg,
        "rated_continuous_power_at_nominal_voltage_mW": nominal_v * continuous_mA,
        "optimistic_continuous_power_mW": optimistic_power_mW,
        "optimistic_30min_energy_J": optimistic_power_mW * 1.8,
        "sleep_30min_energy_J": 1.0 * 1.8,
        "duty_average_30min_energy_J": mean_base_mW * 1.8,
        "simultaneous_active_and_heater_mW": 24.0,
        "nominal_current_ratio_for_24mW": (24.0 / nominal_v) / continuous_mA,
    }


def test_nominal_body_and_capacity_are_distinct():
    w = witness()
    assert math.isclose(w["body_enclosing_diameter_mm"], math.sqrt(50.65))
    assert w["ideal_radial_clearance_mm"] > 0
    assert math.isclose(w["nominal_energy_proxy_mWh"], 16.5)
    assert w["nominal_capacity_fraction_of_250mWh"] < 0.07


def test_continuous_service_fails_even_optimistic_voltage():
    w = witness()
    assert math.isclose(w["optimistic_continuous_power_mW"], 0.825)
    assert w["optimistic_30min_energy_J"] < w["sleep_30min_energy_J"]
    assert math.isclose(w["duty_average_30min_energy_J"], 3.15)
    assert math.isclose(w["nominal_current_ratio_for_24mW"], 32)


def test_mass_is_only_a_residual_not_assembly_credit():
    w = witness()
    assert 789 < w["reference_mass_mg"] < 790
    assert 164 < w["remaining_mass_after_pcm_and_cell_mg"] < 165


if __name__ == "__main__":
    test_nominal_body_and_capacity_are_distinct()
    test_continuous_service_fails_even_optimistic_voltage()
    test_mass_is_only_a_residual_not_assembly_credit()
    print(json.dumps(witness(), indent=2, sort_keys=True))
