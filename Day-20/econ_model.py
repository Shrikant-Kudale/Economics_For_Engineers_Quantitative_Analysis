"""Day 20 - Depreciation: Straight-Line, Declining Balance, Sum-of-Years-Digits."""


def straight_line(cost, salvage, life):
    """D_t = (C - S) / N."""
    return [(cost - salvage) / life] * life


def declining_balance(cost, salvage, life, factor=2.0):
    """D_t = factor/N * BV_{t-1}, never taking book value below salvage."""
    rate = factor / life
    book, out = cost, []
    for _ in range(life):
        dep = min(rate * book, max(0.0, book - salvage))
        out.append(dep)
        book -= dep
    return out


def sum_of_years_digits(cost, salvage, life):
    """D_t = (C - S) * (N - t + 1) / [N(N + 1)/2]."""
    syd = life * (life + 1) / 2
    return [(cost - salvage) * (life - t + 1) / syd for t in range(1, life + 1)]


def schedule(name, dep, cost):
    print(f"\n{name}")
    print("  Year  Depreciation  Book value")
    book = cost
    for t, d in enumerate(dep, start=1):
        book -= d
        print(f"  {t:4d}  {d:12,.0f}  {book:10,.0f}")


def after_tax_saving(dep, tax_rate):
    return [d * tax_rate for d in dep]


def main():
    cost, salvage, life = 1_000_000, 100_000, 5
    sl = straight_line(cost, salvage, life)
    db = declining_balance(cost, salvage, life)
    syd = sum_of_years_digits(cost, salvage, life)
    schedule("Straight-line", sl, cost)
    schedule("Double declining balance", db, cost)
    schedule("Sum-of-years-digits", syd, cost)
    print(f"\nTotals: SL={sum(sl):,.0f}, DB={sum(db):,.0f}, SYD={sum(syd):,.0f}")
    # Tax shield (30% tax) and its present worth at 10%
    tax, rate = 0.30, 0.10
    for name, dep in (("SL", sl), ("DDB", db), ("SYD", syd)):
        shield = after_tax_saving(dep, tax)
        pw = sum(s / (1 + rate) ** t for t, s in enumerate(shield, start=1))
        print(f"PW of tax shield ({name}) = Rs {pw:,.0f}")


if __name__ == "__main__":
    main()
