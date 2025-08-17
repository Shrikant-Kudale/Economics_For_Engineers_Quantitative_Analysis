"""Day 17 - IRR and Incremental IRR Analysis using scipy.optimize.brentq."""
import numpy as np
from scipy.optimize import brentq

MARR = 0.12


def npv(rate, flows):
    return sum(cf / (1 + rate) ** t for t, cf in enumerate(flows))


def irr(flows, low=-0.9, high=10.0):
    """Root of NPV(r) = 0 bracketed in [low, high]; None if no sign change."""
    if npv(low, flows) * npv(high, flows) > 0:
        return None
    return brentq(lambda r: npv(r, flows), low, high)


def sign_changes(flows):
    signs = [np.sign(cf) for cf in flows if cf != 0]
    return int(sum(1 for a, b in zip(signs, signs[1:]) if a != b))


def main():
    a = [-500000, 150000, 160000, 170000, 180000, 190000]
    b = [-800000, 230000, 240000, 250000, 260000, 270000]
    irr_a, irr_b = irr(a), irr(b)
    print(f"IRR(A) = {irr_a:.4%}, IRR(B) = {irr_b:.4%}  (MARR = {MARR:.0%})")
    print(f"Sign changes in A: {sign_changes(a)} -> unique IRR expected")
    # Highest IRR can mislead; use the incremental IRR on the extra investment
    inc = [fb - fa for fa, fb in zip(a, b)]
    irr_inc = irr(inc)
    print(f"Incremental flows B - A: {inc}")
    if irr_inc is None:
        print("Incremental IRR does not exist in the search interval")
    else:
        print(f"Incremental IRR = {irr_inc:.4%}")
        choice = "B (larger investment)" if irr_inc > MARR else "A (smaller investment)"
        print(f"Incremental IRR vs MARR -> choose {choice}")
    print(f"NPV(A) = {npv(MARR, a):,.0f}, NPV(B) = {npv(MARR, b):,.0f}")
    # Non-conventional flows: two sign changes
    odd = [-1000, 3600, -3000]
    print(f"\nNon-conventional flows have {sign_changes(odd)} sign changes")
    x_roots = np.roots([-3000, 3600, -1000])      # polynomial in x = 1/(1+r)
    rates = sorted(1 / x - 1 for x in x_roots.real)
    print("Multiple IRRs:", [f"{r:.2%}" for r in rates])


if __name__ == "__main__":
    main()
