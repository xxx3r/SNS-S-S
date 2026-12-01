"""Static radiation sensitivity for the accepted escape-route parameters."""

import math


DIAMETER_M = 0.01
EMISSIVITY = 0.10
STEFAN_BOLTZMANN = 5.670374419e-8
PACKAGE_CONDUCTANCE_W_K = 0.000169575
REFERENCE_K = 270.0
ENVIRONMENT_K = 3.0
COLD_K = 233.15
INITIAL_K = 283.15
ECLIPSE_S = 1800

area = math.pi * DIAMETER_M**2
radiation_coefficient = EMISSIVITY * STEFAN_BOLTZMANN * area
linear_conductance = 4 * radiation_coefficient * REFERENCE_K**3
core_mass = math.pi * 0.008**3 * 1800 / 6
shell_mass = math.pi * (DIAMETER_M**3 - 0.008**3) * 1200 / 6
sensible_capacity = (900 * core_mass + 1000 * shell_mass) * 0.5
latent_reserve = (core_mass + shell_mass) * 0.5 * 180000
reserve = sensible_capacity * (INITIAL_K - COLD_K) + latent_reserve


def losses(temperature):
    """Return package, accepted linear radiation and fourth-power radiation in W."""
    delta = temperature - ENVIRONMENT_K
    return (
        PACKAGE_CONDUCTANCE_W_K * delta,
        linear_conductance * delta,
        radiation_coefficient * (temperature**4 - ENVIRONMENT_K**4),
    )


def main():
    print("Temperature (K) | Linear radiation (mW) | Fourth-power radiation (mW)")
    for temperature in (COLD_K, 253.15, INITIAL_K):
        _, linear, physical = losses(temperature)
        print(f"{temperature:.2f} | {1000 * linear:.5f} | {1000 * physical:.5f}")

    package, linear, physical = losses(COLD_K)
    for label, radiation in (("Accepted linear", linear), ("Fourth-power sensitivity", physical)):
        minimum_loss = (package + radiation) * ECLIPSE_S
        necessary_heat = max(0.0, minimum_loss - reserve)
        print(f"{label}: minimum loss {minimum_loss:.5f} J, heater lower bound {necessary_heat:.5f} J")


if __name__ == "__main__":
    main()
