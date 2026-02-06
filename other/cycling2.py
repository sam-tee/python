import numpy as np

# set these values beforehand
# power in watts
power = 200
# CdA of setup
cda = 0.25
# Gravity
g = 9.80665
# Air density
rho = 1.225
# Headwind Velocity in m/s (negative for tailwind)
headwinds = [-5, 0, 5]
# Mass of system (ie rider + bike)
mass = 90
# gradient
gradients = [0, -0.02, -0.04]
# rolling resistance
c_rr = 0.005
# wheel size (mm)
wheel = 622
# tyre size (mm)
tyre = 28
wheel_circ = (wheel + 2 * tyre) * np.pi / 1000
# chainring
chainring = 40


def speed(grad, v_hw):
    A = 0.5 * cda * rho
    B = v_hw * cda * rho
    C = (
        g * mass * (np.sin(np.arctan(grad)) + np.cos(np.arctan(grad)) * c_rr)
        + 0.5 * cda * rho * v_hw**2
    )
    D = -1 * power
    coef = [A, B, C, D]
    roots = np.roots(coef)
    v: float = 0.0
    for i in roots:
        if i >= 0:
            v = float(np.real(i))
    print(f"Speed is {np.round(v, 2)}m/s or {np.round(v * 3.6, 2)}km/h")
    # calculates how many revolutions a minute the wheel does
    wheel_revolutions = v / wheel_circ * 60
    c100 = wheel_revolutions / 100
    c80 = wheel_revolutions / 80
    c60 = wheel_revolutions / 60
    t100 = np.round(chainring / c100)
    t80 = np.round(chainring / c80)
    t60 = np.round(chainring / c60)
    print(f"Headwind: {v_hw:5}  Gradient: {grad:5}")
    print(f"{'Cadence':15} {'60':10}{'80':10}{'100':10}")
    print(
        f"{'Ratio':10}{np.round(c60, 1):10}{np.round(c80, 1):10}{np.round(c100, 1):10}"
    )
    print(f"{'Cog':10}{t60:10}{t80:10}{t100:10}")
    print("\n\n\n")


for i in gradients:
    for j in headwinds:
        speed(i, j)
