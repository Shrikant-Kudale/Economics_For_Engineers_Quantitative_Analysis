"""Day 05 - Utility Maximisation and Indifference Curves."""
import numpy as np
from scipy.optimize import minimize

ALPHA = 0.6                 # Cobb-Douglas exponent on good X
PX, PY, INCOME = 20.0, 10.0, 1000.0


def utility(x, y, alpha=ALPHA):
    return (x ** alpha) * (y ** (1 - alpha))


def mrs(x, y, alpha=ALPHA):
    """MRS = MUx/MUy = alpha*y / ((1-alpha)*x)."""
    return alpha * y / ((1 - alpha) * x)


def analytic_optimum():
    """For Cobb-Douglas: x* = alpha*M/Px, y* = (1-alpha)*M/Py."""
    return ALPHA * INCOME / PX, (1 - ALPHA) * INCOME / PY


def numeric_optimum():
    cons = {"type": "eq", "fun": lambda v: PX * v[0] + PY * v[1] - INCOME}
    res = minimize(lambda v: -utility(v[0], v[1]), x0=[10.0, 10.0],
                   bounds=[(1e-6, None), (1e-6, None)], constraints=[cons],
                   method="SLSQP")
    return res.x


def indifference_curve(u_level, x_values, alpha=ALPHA):
    """Solve U = x^a y^(1-a) for y: y = (U / x^a)^(1/(1-a))."""
    return (u_level / x_values ** alpha) ** (1 / (1 - alpha))


def main():
    x_a, y_a = analytic_optimum()
    x_n, y_n = numeric_optimum()
    print(f"Analytic  : x*={x_a:.2f}, y*={y_a:.2f}, U={utility(x_a, y_a):.3f}")
    print(f"Numeric   : x*={x_n:.2f}, y*={y_n:.2f}, U={utility(x_n, y_n):.3f}")
    print(f"MRS at optimum = {mrs(x_a, y_a):.3f}; price ratio = {PX / PY:.3f}")
    xs = np.array([10.0, 20.0, 30.0, 40.0, 60.0])
    print("Indifference curve through the optimum:")
    for x, y in zip(xs, indifference_curve(utility(x_a, y_a), xs)):
        print(f"  x={x:5.1f}  y={y:7.2f}")


if __name__ == "__main__":
    main()
