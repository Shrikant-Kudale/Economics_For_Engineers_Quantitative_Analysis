"""Day 28 - Fiscal Policy: Budgeting, Multipliers and Crowding Out."""


def spending_multiplier(mpc, tax_rate=0.0, import_rate=0.0):
    """k = 1 / (1 - MPC (1 - t) + m)."""
    return 1 / (1 - mpc * (1 - tax_rate) + import_rate)


def tax_multiplier(mpc):
    """Lump-sum tax multiplier = -MPC / (1 - MPC)."""
    return -mpc / (1 - mpc)


def crowding_out(delta_g, mpc, tax_rate, interest_sensitivity, money_sensitivity):
    """Simplified IS-LM style: higher income raises interest rates and cuts
    investment, so the net gain is gross / (1 + k*d/h)."""
    k = spending_multiplier(mpc, tax_rate)
    gross = k * delta_g
    ratio = k * interest_sensitivity / money_sensitivity
    return gross, gross / (1 + ratio)


def debt_ratio_path(debt_ratio, deficit_ratio, growth, years):
    """b_{t+1} = (b_t + deficit) / (1 + g)."""
    path = [debt_ratio]
    for _ in range(years):
        debt_ratio = (debt_ratio + deficit_ratio) / (1 + growth)
        path.append(debt_ratio)
    return path


def main():
    mpc = 0.8
    print(f"Simple multiplier = {spending_multiplier(mpc):.2f}")
    print(f"With 20% tax and 10% import leakage = "
          f"{spending_multiplier(mpc, 0.20, 0.10):.3f}")
    print(f"Lump-sum tax multiplier = {tax_multiplier(mpc):.2f}")
    print(f"Balanced-budget multiplier = {spending_multiplier(mpc) + tax_multiplier(mpc):.2f}")
    # Rs 20,000 crore infrastructure stimulus
    delta_g = 20000
    gross, net = crowding_out(delta_g, mpc, 0.20, 0.35, 1.2)
    print(f"\nStimulus Rs {delta_g:,} cr: gross GDP gain = {gross:,.0f}, "
          f"after crowding out = {net:,.0f}")
    print(f"Crowded-out amount = {gross - net:,.0f}")
    # Government budget (Rs thousand crore)
    revenue = {"Income tax": 600, "GST": 800, "Non-tax": 200}
    spending = {"Defence": 450, "Subsidies": 400, "Interest": 300, "Capex": 800}
    total_rev, total_exp = sum(revenue.values()), sum(spending.values())
    fiscal_deficit = total_exp - total_rev
    primary_deficit = fiscal_deficit - spending["Interest"]
    print(f"\nRevenue {total_rev}, expenditure {total_exp}")
    print(f"Fiscal deficit = {fiscal_deficit} ({fiscal_deficit / 15000:.1%} of GDP 15000)")
    print(f"Primary deficit = {primary_deficit}")
    path = debt_ratio_path(0.80, 0.045, 0.07, 5)
    print("Debt/GDP path:", [f"{b:.1%}" for b in path])


if __name__ == "__main__":
    main()
