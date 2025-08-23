"""Day 23 - Inflation-Adjusted Cash Flows and the Fisher Equation."""


def nominal_rate(real, inflation):
    """Fisher: (1 + i) = (1 + r)(1 + f)  ->  i = r + f + r f."""
    return (1 + real) * (1 + inflation) - 1


def real_rate(nominal, inflation):
    """r = (i - f) / (1 + f)."""
    return (nominal - inflation) / (1 + inflation)


def pw(flows, rate, start=1):
    return sum(cf / (1 + rate) ** t for t, cf in enumerate(flows, start=start))


def main():
    i_nom, f = 0.14, 0.06
    r = real_rate(i_nom, f)
    print(f"Nominal {i_nom:.2%}, inflation {f:.2%} -> real rate {r:.4%}")
    print(f"Check: nominal from Fisher = {nominal_rate(r, f):.4%}")
    print(f"Rough approximation i - f = {i_nom - f:.2%} (overstates real rate)")
    # Machine of Rs 12 lakh saving Rs 3 lakh/yr in today's rupees for 6 years
    invest, saving, years = 1_200_000, 300_000, 6
    real_flows = [saving] * years
    nominal_flows = [saving * (1 + f) ** t for t in range(1, years + 1)]
    npv_real = -invest + pw(real_flows, r)
    npv_nominal = -invest + pw(nominal_flows, i_nom)
    print(f"\nNPV using real cash flows at real rate  = Rs {npv_real:,.0f}")
    print(f"NPV using nominal flows at nominal rate = Rs {npv_nominal:,.0f}")
    # Mixing units gives a wrong answer
    wrong = -invest + pw(real_flows, i_nom)
    print(f"WRONG (real flows at nominal rate) NPV = Rs {wrong:,.0f}")
    # Purchasing power of a fixed Rs 10 lakh receivable in 5 years
    future = 1_000_000
    print(f"\nRs {future:,} after 5 yrs buys goods worth "
          f"Rs {future / (1 + f) ** 5:,.0f} in today's money")
    # Loan instalment in nominal vs constant rupees
    emi = 2_000_000 * i_nom * (1 + i_nom) ** 5 / ((1 + i_nom) ** 5 - 1)
    print(f"Level nominal annual payment = Rs {emi:,.0f}")
    for t in (1, 3, 5):
        print(f"  Year {t}: payment in constant rupees = Rs {emi / (1 + f) ** t:,.0f}")
    # A cost escalating at 8% while general inflation is 6%
    cost_real_growth = (1.08 / 1.06) - 1
    print(f"Real escalation of a cost growing 8% = {cost_real_growth:.3%}")


if __name__ == "__main__":
    main()
