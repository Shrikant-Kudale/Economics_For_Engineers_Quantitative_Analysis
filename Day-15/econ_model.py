"""Day 15 - Arithmetic and Geometric Gradient Cash Flow Series."""


def p_a(i, n):
    return ((1 + i) ** n - 1) / (i * (1 + i) ** n)


def p_g(i, n):
    """(P/G, i, n) = [(1+i)^n - i n - 1] / [i^2 (1+i)^n]"""
    return ((1 + i) ** n - i * n - 1) / (i ** 2 * (1 + i) ** n)


def a_g(i, n):
    """(A/G, i, n) = 1/i - n / ((1+i)^n - 1)"""
    return 1 / i - n / ((1 + i) ** n - 1)


def geometric_pw(a1, g, i, n):
    """P = A1 [1 - ((1+g)/(1+i))^n] / (i - g); P = n A1/(1+i) if i == g."""
    if abs(i - g) < 1e-12:
        return n * a1 / (1 + i)
    return a1 * (1 - ((1 + g) / (1 + i)) ** n) / (i - g)


def brute_force_pw(flows, i):
    return sum(cf / (1 + i) ** t for t, cf in enumerate(flows, start=1))


def main():
    i, n = 0.12, 6
    # Maintenance cost: Rs 20,000 in year 1, rising Rs 5,000 every year
    base, g = 20000, 5000
    pw = base * p_a(i, n) + g * p_g(i, n)
    eua = base + g * a_g(i, n)
    print(f"Arithmetic gradient: PW = Rs {pw:,.2f}, equivalent annual = Rs {eua:,.2f}")
    flows = [base + g * t for t in range(n)]
    print(f"Brute-force check  : PW = Rs {brute_force_pw(flows, i):,.2f}")
    # Energy savings: Rs 1,00,000 in year 1, growing 8% per year for 10 years
    a1, rate, years = 100000, 0.08, 10
    pw_geo = geometric_pw(a1, rate, i, years)
    flows_geo = [a1 * (1 + rate) ** t for t in range(years)]
    print(f"\nGeometric gradient: PW = Rs {pw_geo:,.2f}")
    print(f"Brute-force check : PW = Rs {brute_force_pw(flows_geo, i):,.2f}")
    # Special case i = g
    print(f"i = g case (12%): PW = Rs {geometric_pw(a1, 0.12, 0.12, years):,.2f}")
    # Compare against a level annuity of the same first-year amount
    level = a1 * p_a(i, years)
    print(f"Level annuity of Rs {a1:,} for {years} yrs: PW = Rs {level:,.2f}")
    print(f"Growth premium = Rs {pw_geo - level:,.2f}")


if __name__ == "__main__":
    main()
