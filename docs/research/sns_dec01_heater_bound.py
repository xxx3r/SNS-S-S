"""SNS Dec 1 noncanonical Formula constraint; no world generation.
Inputs transcribed from accepted main fffaedf62 (full SHA below).
Sources: configs/qst_stor_0002_escape_routes.json,
configs/thermal_geometry_ranges.json, src/sim/thermal_geometry.py,
src/sim/thermal_storage.py, experiments/architectural_escape_comparison.py.
This is an algebraic necessary bound, not a replay or a physical measurement.
"""
import math

SOURCE = 'fffaedf62cb77742643f41ae483b430591061094'
outer, core = 0.01, 0.008
m_core = math.pi * core**3 / 6 * 1800
m_shell = math.pi * (outer**3 - core**3) / 6 * 1200
mass = m_core + m_shell
C_geometry = 900*m_core + 1000*m_shell
C_sensible = C_geometry * 0.5
latent = mass * 0.5 * 180000
G_package = 0.000169575
G_rad = 4 * 0.10 * 5.670374419e-8 * math.pi * outer**2 * 270**3
G = G_package + G_rad
T_initial, T_min, T_env = 283.15, 233.15, 3.0
duration, step, heater = 1800, 5, 0.08
# If all sampled temperatures meet T_min, each modeled heat-loss step
# loses at least G*(T_min-T_env)*dt. Sensible and latent heat release
# cannot exceed these initial-to-minimum and initial latent reserves.
loss_min = G*(T_min-T_env)*duration
reserve = C_sensible*(T_initial-T_min) + latent
lower = max(0, loss_min-reserve)
quantized = math.ceil(lower/(step*heater))*step*heater
upper = heater*duration
assert 0 <= lower <= quantized <= upper
assert math.isclose(C_geometry, 0.7409132114226169, rel_tol=1e-12)
assert math.isclose(quantized, 39.2, abs_tol=1e-10)
print(f'Source: {SOURCE}')
for name, value, unit in [('Mass',mass*1000,'g'),('Geometry heat capacity',C_geometry,'J/K'),('Sensible heat capacity',C_sensible,'J/K'),('Maximum PCM release',latent,'J'),('Linearized radiation conductance',G_rad*1e6,'uW/K'),('Total modeled conductance',G*1e6,'uW/K'),('Minimum integrated modeled loss',loss_min,'J'),('Maximum sensible plus latent reserve',reserve,'J'),('Necessary external heater energy lower bound',lower,'J'),('Step-quantized lower bound',quantized,'J'),('Installed capacity upper bound',upper,'J'),('Minimum activation fraction',quantized/upper*100,'%'),('Post-PCM 20 K reserve',20*C_sensible,'J'),('Post-PCM gross-loss allowance',20+20*C_sensible/duration*1000,'mW')]:
    print(f'{name}: {value:.6f} {unit}')
print('Actual integrated heater energy: UNKNOWN. No simulation executed.')
