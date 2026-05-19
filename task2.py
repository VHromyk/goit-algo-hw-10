import numpy as np
import scipy.integrate as spi


def f(x):
    return x**2


def monte_carlo_integrate(func, a, b, n=100_000):
    x = np.random.uniform(a, b, n)
    return (b - a) * np.mean(func(x))


def run_task2():
    a, b = 0, 2

    mc_result = monte_carlo_integrate(f, a, b)
    quad_result, quad_error = spi.quad(f, a, b)
    analytical = b**3 / 3 - a**3 / 3

    print(f"Метод Монте-Карло: {mc_result:.6f}")
    print(f"scipy quad:        {quad_result:.6f} (похибка ≈ {quad_error:.2e})")
    print(f"Аналітично:        {analytical:.6f}")
    print(
        f"Відхилення МК:     {abs(mc_result - analytical):.6f} ({abs(mc_result - analytical) / analytical * 100:.3f}%)"
    )
