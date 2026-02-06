import csv

import numpy as np

# physics constants
GRAVITY: float = 9.80665
RHO_AIR: float = 1.225
# bike constants
CDA: float = 0.3
CRR: float = 0.005
SYSTEM_MASS: float = 90
TYRE_WIDTH: float = 28
WHEEL_DIAMETER: float = 622.0
WHEEL_CIRC: float = (WHEEL_DIAMETER + 2 * TYRE_WIDTH) * np.pi / 1000
# set as path for data
DATA_CSV = "/home/sam/work/Python-Scripts/bike-data.csv"


# range of cadences to calculate
cadences = [i for i in range(60, 130, 10)]
# range of gradients to calculate
gradients = [i / 100 for i in range(-5, 16, 1)]
# range of windspeeds to calculate
windspeeds = [i for i in range(-18, 19, 1)]
# range of speeds to calculate
speeds = [i for i in range(1, 21, 1)]
chainring = 40


# Headers
headers = ["Power", "Speed", "Windspeed", "Gradient", "Cadence", "Ratio"]


def write_data(data):
    pass


def power_calculator(grad: float, speed: float, wind: float) -> float:
    f_grav = SYSTEM_MASS * GRAVITY * np.sin(np.arctan(grad))
    f_rr = CRR * SYSTEM_MASS * GRAVITY * np.cos(np.arctan(grad))
    f_drag = 0.5 * CDA * RHO_AIR * (speed + wind) ** 2
    if wind < speed:
        f_drag *= -1
    return speed * (f_rr + f_grav + f_drag)


def speed_calculator(grad: float, power: float, wind: float) -> float:
    # co-efs for ax^3 + bx^2 + cx + d
    coefs: list[float] = [
        0.5 * CDA * RHO_AIR,
        wind * CDA * RHO_AIR,
        (
            GRAVITY
            * SYSTEM_MASS
            * (np.sin(np.arctan(grad)) + np.cos(np.arctan(grad)) * CRR)
            + 0.5 * CDA * RHO_AIR * wind**2
        ),
        -power,
    ]
    roots = np.roots(coefs)
    speed: float = 0.0
    for i in roots:
        if np.real(i) >= 0:
            speed = np.real(i)
    return speed


with open(Data_csv, mode="w", encoding="UTF-8") as f:
    writer = csv.writer(f)
    writer.writerow(headers)
for i in speeds:
    wheel_rpm = i / wheel_circ * 60
    for j in windspeeds:
        for k in gradients:
            power = power_calculator(i, k, j)
            for l in cadences:
                if power >= 0:
                    ratio = wheel_rpm / l
                    temp = [power, i, j, k, l, ratio]
                else:
                    temp = [power, i, j, k, 0, 0]
                with open(Data_csv, mode="a", encoding="UTF-8") as f:
                    writer = csv.writer(f)
                    writer.writerow(temp)
