import time

import matplotlib.pyplot as plt
import numpy as np

FIB_FUNCTIONS = []


def register_fib(func):
    FIB_FUNCTIONS.append(func)


def matrix_multiply(matA: list[list[int]], matB: list[list[int]]) -> list[list[int]]:
    if len(matA[0]) != len(matB):
        raise ValueError("The dimensionality of a and b are incompatible")
    return [
        [sum(a * b for a, b in zip(A_row, B_col)) for B_col in zip(*matB)]
        for A_row in matA
    ]


def matrix_power(matrix: list[list[int]], power: int) -> list[list[int]]:
    if power == 1:
        return matrix
    elif power == 2:
        return matrix_multiply(matrix, matrix)
    if power % 2 != 0:
        return matrix_multiply(matrix, matrix_power(matrix, power - 1))
    else:
        intermediate = matrix_power(matrix, power // 2)
        return matrix_multiply(intermediate, intermediate)


@register_fib
def fib_matrix_simple(n: int) -> int:
    if n in [0, 1]:
        return n
    return matrix_power([[1, 1], [1, 0]], n - 1)[0][0]


@register_fib
def fib_matrix_other(n: int) -> int:
    if n in [0, 1]:
        return n
    return matrix_power([[2, 1], [1, 1]], n // 2)[n % 2 - 1][0]


@register_fib
def fib_matrix_np(n: int) -> int:
    if n in [0, 1]:
        return n
    matrix = np.matrix([[1, 1], [1, 0]])
    return np.linalg.matrix_power(matrix, n - 1)[0, 0]


def fib_naive(n: int) -> int:
    if n in [0, 1]:
        return n
    a_1, a_0 = 1, 0
    for i in range(n - 1):
        a_1, a_0 = a_1 + a_0, a_1
    return a_1


def fib_recursive(n) -> int:
    def _fib_helper(n: int) -> int:
        if n in [0, 1]:
            return n
        return _fib_helper(n - 1) + _fib_helper(n - 2)

    return _fib_helper(n)


def fib_rec_cache(n: int) -> int:
    cache: dict[int, int] = {}

    def _fib_helper(n: int) -> int:
        if n in cache:
            return cache[n]
        if n in [0, 1]:
            return n
        output = _fib_helper(n - 1) + _fib_helper(n - 2)
        cache[n] = output
        return output

    return _fib_helper(n)


runs = 50_000

times = [[] for i in FIB_FUNCTIONS]
for j, f in enumerate(FIB_FUNCTIONS):
    fib = {}
    for i in range(0, runs, 10):
        start: float = time.time()
        fib[i] = f(i)
        end: float = time.time()
        times[j].append(end - start)
    plt.plot(times[j], label=f"{f.__name__}")
    rand = np.random.randint(runs)


plt.legend()
plt.savefig("test.png")
