"""Day 25 - GDP by the Expenditure, Income and Value-Added Approaches."""


def gdp_expenditure(c, i, g, x, m):
    """GDP = C + I + G + (X - M)."""
    return c + i + g + (x - m)


def gdp_income(wages, rent, interest, profit, mixed_income, depreciation,
               indirect_taxes, subsidies):
    """GDP at market price = factor incomes + depreciation + net indirect taxes."""
    ndp_fc = wages + rent + interest + profit + mixed_income
    return ndp_fc + depreciation + (indirect_taxes - subsidies)


def gdp_value_added(stages):
    """Sum of (output - intermediate consumption) over all producers."""
    return sum(output - inputs for output, inputs in stages.values())


def growth_rate(new, old):
    return (new - old) / old


def main():
    # Toy economy, Rs thousand crore
    gdp_e = gdp_expenditure(c=150, i=55, g=35, x=30, m=32)
    gdp_i = gdp_income(wages=100, rent=10, interest=15, profit=45,
                       mixed_income=30, depreciation=17, indirect_taxes=28,
                       subsidies=7)
    stages = {"Agriculture": (40, 6), "Mining": (18, 4), "Steel": (60, 28),
              "Machinery": (110, 70), "Services": (158, 40)}
    gdp_v = gdp_value_added(stages)
    print(f"Expenditure approach : {gdp_e}")
    print(f"Income approach      : {gdp_i}")
    print(f"Value-added approach : {gdp_v}")
    print(f"All three agree: {gdp_e == gdp_i == gdp_v}")
    ndp_mp = gdp_e - 17
    nit = 28 - 7
    print(f"NDP at market price = {ndp_mp}; NDP at factor cost = {ndp_mp - nit}")
    print(f"Trade balance = {30 - 32} (net exports drag GDP slightly)")
    # Nominal vs real GDP with a base-year price index
    nominal = {2023: 238.0, 2024: 262.0}
    deflator = {2023: 100.0, 2024: 106.5}
    real = {y: nominal[y] / deflator[y] * 100 for y in nominal}
    print(f"Real GDP: {real[2023]:.1f} -> {real[2024]:.1f}")
    print(f"Nominal growth = {growth_rate(nominal[2024], nominal[2023]):.2%}")
    print(f"Real growth    = {growth_rate(real[2024], real[2023]):.2%}")
    for name, value in (("Consumption", 150), ("Investment", 55), ("Government", 35)):
        print(f"  {name:12s} share of GDP = {value / gdp_e:.1%}")
    # Double counting: summing gross output overstates GDP
    gross_output = sum(out for out, _ in stages.values())
    print(f"Sum of gross output = {gross_output} (double counts intermediates)")


if __name__ == "__main__":
    main()
