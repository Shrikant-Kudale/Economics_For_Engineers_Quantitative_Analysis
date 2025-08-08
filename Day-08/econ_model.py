"""Day 08 - Break-Even Analysis, CVP and Margin of Safety."""
from scipy.optimize import brentq

PRICE = 120.0              # selling price per unit (Rs)
VAR_COST = 70.0            # variable cost per unit (Rs)
FIXED = 500000.0           # fixed cost per period (Rs)


def profit(q, price=PRICE, vc=VAR_COST, fixed=FIXED):
    return (price - vc) * q - fixed


def break_even_units(price=PRICE, vc=VAR_COST, fixed=FIXED):
    """BEP = FC / (P - VC) = FC / contribution margin per unit."""
    return fixed / (price - vc)


def units_for_target(target, price=PRICE, vc=VAR_COST, fixed=FIXED):
    return (fixed + target) / (price - vc)


def main():
    cm = PRICE - VAR_COST
    cm_ratio = cm / PRICE
    bep = break_even_units()
    print(f"Contribution margin = Rs {cm:.0f}/unit, CM ratio = {cm_ratio:.2%}")
    print(f"Break-even = {bep:,.0f} units = Rs {bep * PRICE:,.0f} sales")
    print(f"Break-even sales via FC/CM ratio = Rs {FIXED / cm_ratio:,.0f}")
    root = brentq(profit, 1, 100000)
    print(f"brentq root of profit(q) = {root:,.1f} units")
    actual = 14000
    mos = (actual - bep) / actual
    print(f"Actual sales {actual:,} units -> margin of safety = {mos:.1%}")
    print(f"Profit at actual volume = Rs {profit(actual):,.0f}")
    dol = (cm * actual) / profit(actual)
    print(f"Degree of operating leverage = {dol:.2f}")
    target = 300000
    print(f"Units for Rs {target:,} profit = {units_for_target(target):,.0f}")
    # Multi-product sales mix: 60% Model A (CM 50), 40% Model B (CM 35)
    avg_cm = 0.6 * 50 + 0.4 * 35
    print(f"Mix break-even = {FIXED / avg_cm:,.0f} units (avg CM Rs {avg_cm:.0f})")
    # What-if: price falls 10%
    new_bep = break_even_units(price=PRICE * 0.9)
    print(f"BEP if price cut 10% = {new_bep:,.0f} units")


if __name__ == "__main__":
    main()
