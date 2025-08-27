"""Day 27 - Monetary Policy: Repo Rate, Money Multiplier and Open Market Ops."""


def simple_multiplier(reserve_ratio):
    """m = 1 / rr."""
    return 1 / reserve_ratio


def money_multiplier(cash_ratio, reserve_ratio):
    """m = (1 + c) / (c + rr), c = currency/deposit ratio."""
    return (1 + cash_ratio) / (cash_ratio + reserve_ratio)


def deposit_expansion(initial_deposit, reserve_ratio, rounds):
    """Round-by-round lending: shows convergence to D/rr."""
    total, lendable = 0.0, initial_deposit
    for _ in range(rounds):
        total += lendable
        lendable *= (1 - reserve_ratio)
    return total


def taylor_rule(inflation, target, output_gap, neutral_real=2.0):
    """i = r* + pi + 0.5 (pi - pi*) + 0.5 gap."""
    return neutral_real + inflation + 0.5 * (inflation - target) + 0.5 * output_gap


def main():
    rr = 0.10
    print(f"Simple money multiplier at rr=10%: {simple_multiplier(rr):.2f}")
    print(f"With cash drain c=0.20: {money_multiplier(0.20, rr):.3f}")
    for rounds in (1, 5, 20, 100):
        print(f"  Rs 1000 deposit after {rounds:3d} rounds: "
              f"{deposit_expansion(1000, rr, rounds):,.1f}")
    # Open market operation: central bank buys Rs 500 crore of securities
    base_injection = 500.0
    m = money_multiplier(0.20, 0.10)
    print(f"\nOMO purchase Rs {base_injection:.0f} cr -> money supply +"
          f" Rs {base_injection * m:,.0f} cr")
    print(f"OMO sale of Rs 300 cr -> money supply -Rs {300 * m:,.0f} cr")
    # Repo rate transmission to a project loan
    repo, spread = 6.50, 2.75
    for new_repo in (6.50, 6.25, 6.75):
        lending = new_repo + spread
        emi = 5_000_000 * (lending / 1200) / (1 - (1 + lending / 1200) ** -120)
        print(f"Repo {new_repo:.2f}% -> lending {lending:.2f}%, "
              f"10-yr EMI on Rs 50 lakh = Rs {emi:,.0f}")
    print(f"\nTaylor-rule policy rate (pi=6.2, target=4, gap=-1) = "
          f"{taylor_rule(6.2, 4.0, -1.0):.2f}%")
    # Quantity theory: MV = PY
    money, velocity, real_output = 2500.0, 1.8, 3000.0
    print(f"Price level implied by MV = PY: {money * velocity / real_output:.3f}")


if __name__ == "__main__":
    main()
