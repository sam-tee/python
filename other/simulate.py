import math
import random

import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression

calc_data, indy, test1, test2, avg, dep = [], [], [], [], [], []


def generate_indy():
    # generates the independant variable (what you change, y)
    min_val = float(input("lowest value"))
    steps = int(input("number of steps"))
    step_length = float(input("step length"))
    for i in range(steps):
        indy.append(min_val)
        min_val += step_length


def calc_actual():
    generate_indy()
    for i in indy:
        # write eqn for generating dependent (what you measure, what will be x)
        tmp = (2 * i / 9.81) ** 0.5
        calc_data.append(tmp)


def simulate_error(actual, error):
    # generates an absolute value for the error
    error_abs_max = actual * error
    # randomises the error within the margin
    error_simulated = random.uniform(error_abs_max * -1, error_abs_max)
    # returns the reading with error
    reading_simulated = actual + error_simulated
    return reading_simulated


def generate_tests():
    calc_actual()
    # asks the desired error
    error1 = float(input("error percentage multiplier"))
    # generates two sets of data, test1 and test2 with erroneus data
    for i in calc_data:
        tmp1 = simulate_error(i, error1)
        test1.append(tmp1)
        tmp2 = simulate_error(i, error1)
        test2.append(tmp2)


def test_average():
    generate_tests()
    # gets the average of the two readings
    for i in range(len(test1)):
        avg.append((test1[i] + test2[i]) / 2)


def post_processing():
    test_average()
    for i in avg:
        # implement a function for post processing - turning the measurement into what you are plotting
        temp = (i) ** 2
        dep.append(temp)


def print_data():
    post_processing()
    # prints the headers of the table
    print(
        "{:<25}{:<25}{:<25}{:<25}{:<25}{:<25}".format(
            "calc", "indy", "test1", "test2", "avg", "dep"
        )
    )
    # prints the data of the table
    for i in range(len(indy)):
        print(
            "{:<25}{:<25}{:<25}{:<25}{:<25}{:<25}".format(
                calc_data[i], indy[i], test1[i], test2[i], avg[i], dep[i]
            )
        )


def graphing(alpha, beta):
    print_data()
    x = np.array(alpha)
    x = x.reshape(-1, 1)
    y = np.array(beta)
    model = LinearRegression().fit(x, y)
    r = (model.score(x, y)) ** 0.5
    m = model.coef_[0]
    c = model.intercept_
    plt.plot(x, y, "ro", ms=2.5)
    t = np.arange(dep[-1] + 1)
    plt.plot(t, m * t + c, linewidth=1)
    plt.ylabel("Distance/m")
    plt.xlabel("Time Squared/s^2")
    plt.text(x[0], y[-1] * 0.8, " r={} \n m={} \n c={}".format(r, m, c))
    plt.axis([0.00, x[-1] * 1.1, 0.00, y[-1] * 1.1])
    plt.show()


# order of dep and indy may have to be changed here depending which axis you want each on
# the first one will end up on the x and the second on the y
graphing(dep, indy)
