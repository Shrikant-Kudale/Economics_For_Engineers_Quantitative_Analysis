"""Day 26 - Inflation Indices (CPI, WPI, GDP Deflator) and Unemployment."""
import numpy as np

# Basket: item -> (base price, current price, base quantity, current quantity)
BASKET = {
    "Food": (100.0, 112.0, 40, 38),
    "Fuel": (80.0, 98.0, 15, 14),
    "Housing": (200.0, 214.0, 25, 26),
    "Transport": (50.0, 56.0, 10, 11),
    "Health": (60.0, 66.0, 10, 11),
}


def laspeyres(basket):
    """CPI-style index: current prices on base-year quantities."""
    num = sum(p1 * q0 for p0, p1, q0, q1 in basket.values())
    den = sum(p0 * q0 for p0, p1, q0, q1 in basket.values())
    return 100 * num / den


def paasche(basket):
    """GDP-deflator-style index: current-year quantities as weights."""
    num = sum(p1 * q1 for p0, p1, q0, q1 in basket.values())
    den = sum(p0 * q1 for p0, p1, q0, q1 in basket.values())
    return 100 * num / den


def fisher_ideal(basket):
    return float(np.sqrt(laspeyres(basket) * paasche(basket)))


def inflation_rate(index_now, index_before):
    return (index_now - index_before) / index_before


def unemployment_rate(unemployed, employed):
    return unemployed / (unemployed + employed)


def main():
    cpi, deflator = laspeyres(BASKET), paasche(BASKET)
    print(f"CPI (Laspeyres) = {cpi:.2f}, Paasche = {deflator:.2f}, "
          f"Fisher = {fisher_ideal(BASKET):.2f}")
    print(f"Inflation since base year (CPI) = {inflation_rate(cpi, 100):.2%}")
    print(f"Year-on-year: CPI 131.0 -> 138.5 gives {inflation_rate(138.5, 131.0):.2%}")
    wpi_weights = np.array([0.64, 0.17, 0.19])       # primary, fuel, manufactured
    wpi_relatives = np.array([152.0, 171.0, 139.0])
    wpi = float(np.dot(wpi_weights, wpi_relatives))
    print(f"WPI (weighted average of relatives) = {wpi:.2f}")
    nominal_gdp, real_gdp = 262.0, 246.0
    print(f"GDP deflator = {100 * nominal_gdp / real_gdp:.2f}")
    # Labour market (millions of people)
    employed, unemployed, working_age = 420.0, 28.0, 700.0
    u = unemployment_rate(unemployed, employed)
    print(f"\nUnemployment rate = {u:.2%}")
    print(f"Labour force participation = {(employed + unemployed) / working_age:.2%}")
    frictional, structural = 12.0, 9.0
    cyclical = unemployed - frictional - structural
    natural = unemployment_rate(frictional + structural, employed)
    print(f"Frictional {frictional}, structural {structural}, cyclical {cyclical}")
    print(f"Natural rate = {natural:.2%}")
    # Okun-style estimate: 1 point above natural rate -> 2 point output gap
    gap = (u - natural) * 100 * 2
    print(f"Output gap (Okun, coefficient 2) = -{gap:.2f}% of potential GDP")
    real_wage = 1.09 / (cpi / 100) - 1
    print(f"Real wage change if nominal wages rise 9% = {real_wage:.2%}")


if __name__ == "__main__":
    main()
