"""Day 14 - Cash Flow Diagrams and Equivalence Factors."""
import numpy as np


def f_p(i, n):
    """(F/P, i, n) = (1 + i)^n"""
    return (1 + i) ** n


def p_f(i, n):
    """(P/F, i, n) = (1 + i)^-n"""
    return (1 + i) ** -n


def f_a(i, n):
    """(F/A, i, n) = ((1 + i)^n - 1) / i"""
    return ((1 + i) ** n - 1) / i


def p_a(i, n):
    """(P/A, i, n) = ((1 + i)^n - 1) / (i (1 + i)^n)"""
    return ((1 + i) ** n - 1) / (i * (1 + i) ** n)


def a_p(i, n):
    """(A/P, i, n) = i (1 + i)^n / ((1 + i)^n - 1)"""
    return 1 / p_a(i, n)


def a_f(i, n):
    """(A/F, i, n) = i / ((1 + i)^n - 1)"""
    return 1 / f_a(i, n)


def cash_flow_table(flows, i):
    """Print each end-of-year flow with its present worth."""
    total = 0.0
    for t, cf in enumerate(flows):
        pw = cf * p_f(i, t)
        total += pw
        print(f"  Year {t}: {cf:>10,.0f}   PW = {pw:>12,.2f}")
    return total


def main():
    i, n = 0.10, 5
    print(f"Factors at i={i:.0%}, n={n}:")
    for name, fn in (("F/P", f_p), ("P/F", p_f), ("F/A", f_a),
                     ("P/A", p_a), ("A/P", a_p), ("A/F", a_f)):
        print(f"  ({name}, 10%, 5) = {fn(i, n):.4f}")
    # Loan of Rs 20 lakh for a CNC machine over 5 years at 10%
    loan = 2_000_000
    payment = loan * a_p(i, n)
    print(f"\nAnnual instalment on Rs {loan:,} loan = Rs {payment:,.2f}")
    # Sinking fund to replace a Rs 12 lakh press in 5 years
    deposit = 1_200_000 * a_f(i, n)
    print(f"Sinking-fund deposit = Rs {deposit:,.2f} per year")
    # Cash flow diagram: outflow at 0, inflows years 1-5
    flows = np.array([-500000, 150000, 150000, 150000, 150000, 150000])
    print("\nCash flow diagram (+ inflow, - outflow):")
    npv = cash_flow_table(flows, i)
    print(f"Net present worth = Rs {npv:,.2f}")
    # Consistency check: P/A equals sum of P/F factors
    check = sum(p_f(i, t) for t in range(1, n + 1))
    print(f"P/A = {p_a(i, n):.4f}, sum of P/F = {check:.4f}")


if __name__ == "__main__":
    main()
