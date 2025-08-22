"""Day 22 - Make-vs-Buy and Cloud CapEx vs OpEx Trade-Offs."""
from scipy.optimize import brentq

RATE = 0.10


def make_cost(q, fixed=400000.0, var=65.0):
    return fixed + var * q


def buy_cost(q, price=90.0):
    return price * q


def pw_annuity(amount, rate, years):
    return amount * ((1 + rate) ** years - 1) / (rate * (1 + rate) ** years)


def onprem_pw(years, capex=5_000_000, opex=600_000, salvage_frac=0.15):
    """Servers bought up front, annual staffing/power, resale value at the end."""
    salvage = capex * salvage_frac / (1 + RATE) ** years
    return capex + pw_annuity(opex, RATE, years) - salvage


def cloud_pw(years, fee=1_500_000, growth=0.0):
    """Pay-as-you-go OpEx, optionally growing every year."""
    if growth == 0.0:
        return pw_annuity(fee, RATE, years)
    return sum(fee * (1 + growth) ** (t - 1) / (1 + RATE) ** t
               for t in range(1, int(years) + 1))


def main():
    q_star = 400000.0 / (90.0 - 65.0)
    root = brentq(lambda q: make_cost(q) - buy_cost(q), 1, 1e6)
    print(f"Make-vs-buy break-even volume = {q_star:,.0f} units (brentq {root:,.0f})")
    for q in (10000, 16000, 25000):
        m, b = make_cost(q), buy_cost(q)
        print(f"  Q={q:6,d}: make Rs {m:>11,.0f} | buy Rs {b:>11,.0f} -> "
              f"{'MAKE' if m < b else 'BUY'}")
    # Idle-capacity penalty: 20% of fixed cost is wasted at low volume
    adj = make_cost(16000) + 0.20 * 400000
    print(f"Make cost with idle-capacity penalty (Q=16,000) = Rs {adj:,.0f}")
    print("\nCloud (OpEx) vs on-premise (CapEx) present worth:")
    for years in (2, 3, 5, 7):
        on, cl = onprem_pw(years), cloud_pw(years)
        print(f"  {years} yrs: on-prem Rs {on:>12,.0f} | cloud Rs {cl:>12,.0f} -> "
              f"{'on-prem' if on < cl else 'cloud'}")
    cross = brentq(lambda y: onprem_pw(y) - cloud_pw(y), 1.0, 15.0)
    print(f"Cross-over horizon ~ {cross:.2f} years")
    grow = cloud_pw(5, growth=0.12)
    print(f"Cloud PW over 5 yrs with 12% annual usage growth = Rs {grow:,.0f}")


if __name__ == "__main__":
    main()
