"""Day 13 - Time Value of Money: Simple/Compound Interest, Nominal/Effective."""
import math
from scipy.optimize import brentq


def simple_future(p, i, n):
    """F = P(1 + i n)."""
    return p * (1 + i * n)


def compound_future(p, i, n):
    """F = P(1 + i)^n."""
    return p * (1 + i) ** n


def effective_rate(nominal, m):
    """i_eff = (1 + r/m)^m - 1 for m compounding periods per year."""
    return (1 + nominal / m) ** m - 1


def continuous_effective(nominal):
    """i_eff = e^r - 1."""
    return math.exp(nominal) - 1


def nominal_from_effective(i_eff, m):
    return m * ((1 + i_eff) ** (1 / m) - 1)


def main():
    p, i, n = 1_000_000, 0.09, 8
    fs, fc = simple_future(p, i, n), compound_future(p, i, n)
    print(f"Simple  F = Rs {fs:,.0f}")
    print(f"Compound F = Rs {fc:,.0f} (extra {fc - fs:,.0f} from interest-on-interest)")
    print("\nNominal 12% p.a. under different compounding:")
    for label, m in (("annual", 1), ("semi-annual", 2), ("quarterly", 4),
                     ("monthly", 12), ("daily", 365)):
        print(f"  {label:12s} i_eff = {effective_rate(0.12, m):.5%}")
    print(f"  continuous   i_eff = {continuous_effective(0.12):.5%}")
    i_q = nominal_from_effective(0.10, 4)
    print(f"\nNominal rate (quarterly) giving 10% effective = {i_q:.4%}")
    # Doubling time: solve (1+i)^n = 2 numerically and with the Rule of 72
    n_double = brentq(lambda t: (1 + 0.08) ** t - 2, 0.1, 50)
    print(f"Doubling time at 8% = {n_double:.2f} yrs (rule of 72 -> {72 / 8:.1f})")
    # Rate needed to grow Rs 5 lakh to Rs 8 lakh in 6 years
    i_req = (800000 / 500000) ** (1 / 6) - 1
    print(f"Required annual rate = {i_req:.3%}")
    # Rs 20,000 deposited at 6% nominal, compounded monthly for 3 years
    f_month = compound_future(20000, 0.06 / 12, 36)
    print(f"Monthly compounding F = Rs {f_month:,.2f}")


if __name__ == "__main__":
    main()
