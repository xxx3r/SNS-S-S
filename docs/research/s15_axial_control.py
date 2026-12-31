"""SNS-TECH-3DI-002 | S15 axial packing control, mm. Proposal for #155.

Reconstruct the REF IV revision 1 optimistic packet box and tolerance
convention. Source component_placement_mm.csv SHA256
6fa53d1382665441f34bc3a0ab9f4d4b951fe0df135177ab54e2ead867a6f34a
plus CAD_PROTOCOL.json and packing_cad.py. Original archive remains external.
Only the clearance convention is applied to the hypothetical packet/contact
pair. The shell test requires containment alone. Contacts move with cell.
Fixed rib and release seats, centered horizontal box, axial translation only. Assume all
electronics can disappear. No claim about other folds, contact designs,
thermal performance, hardware or a complete assembly.
"""
from math import isclose, sqrt


def screen(bend):
    tol, gap = 0.05, 0.10
    radius = (15 - 0.10) / 2 - 0.30
    width = 50 / 6 + 2 * (bend + 0.0025)
    height = 36 * 0.0025 + 35 * 2 * bend
    half = width / 2 + tol
    max_base = sqrt(radius**2 - 2 * half**2) - height - tol
    min_base = 0.700 + 2 * tol + gap
    obstacle_top = max(-4.550, -4.500)  # rib and release respectively
    travel = -3.700 - obstacle_top - 2 * tol - gap
    deficit = min_base - travel - max_base
    # Independent forward substitution at maximum downward travel.
    corner = sqrt(2 * half**2 + (min_base - travel + height + tol)**2)
    assert (corner > radius) == (deficit > 0)
    return max_base, travel, deficit, corner


if __name__ == "__main__":
    mcu_sensor_gap = 4.8 - 2.25 - (2.85 + 2.03) / 2 - 2 * 0.05
    assert isclose(mcu_sensor_gap, 0.010)
    for bend, expected in [(0.05, 0.109735), (0.10, 3.723537)]:
        base, travel, deficit, corner = screen(bend)
        assert isclose(deficit, expected, abs_tol=1e-6)
        print(f"{bend=:.3f} {base=:.6f} {travel=:.6f} {deficit=:.6f} {corner=:.6f}")
