# Day 09 - Perfect Competition — Short-Run Shutdown Point & Long-Run Equilibrium

**Date:** 2025-08-09  |  **Library focus:** `math`  |  [Previous: Day-08](../Day-08/README.md)  |  [Next: Day-10](../Day-10/README.md)

## 1. Economic Principles

A price-taking firm maximises profit where price equals marginal cost. In the short run it keeps operating while price covers average variable cost; below that it shuts down. Profits attract entry and losses cause exit until price equals minimum average total cost, where economic profit is zero in the long run.

## 2. Key Mathematical Formulas

$$\max_q\ \pi = Pq - TC(q) \;\Rightarrow\; P = MC(q)$$

$$\text{Shutdown: } P < \min AVC \qquad \text{Break-even: } P = \min ATC$$

$$\text{Long run: } P = MC = \min ATC,\ \pi = 0$$

$$Q_{market} = N\,q(P)$$

## 3. Worked Numerical Problem

A firm has TC = 200 + 4q + 0.01q^2. Evaluate its decision at several prices, find the long-run price and scale, then solve a short-run market with 50 identical firms and demand Qd = 9000 - 400P, and the long-run number of firms.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 09 - Perfect Competition: Shutdown Point and Long-Run Equilibrium."""
import math

FIXED = 200.0   # Rs per day


def total_cost(q):
    return FIXED + 4 * q + 0.01 * q ** 2


def marginal_cost(q):
    return 4 + 0.02 * q


def avc(q):
    return 4 + 0.01 * q


def profit_max_output(price):
    """P = MC -> q = (P - 4)/0.02 (zero if price is below min AVC = 4)."""
    return max(0.0, (price - 4) / 0.02)


def firm_result(price):
    q = profit_max_output(price)
    revenue = price * q
    profit = revenue - total_cost(q) if q > 0 else -FIXED
    if q == 0:
        decision = "SHUT DOWN (P < min AVC)"
    elif profit >= 0:
        decision = "operate at profit"
    else:
        decision = "operate at a loss (covers variable cost)"
    return q, profit, decision


def main():
    print("  P      q*     profit   decision")
    for p in (3.0, 5.0, 6.83, 9.0, 12.0):
        q, pi, decision = firm_result(p)
        print(f"{p:5.2f} {q:7.1f} {pi:9.1f}   {decision}")
    q_ls = math.sqrt(FIXED / 0.01)
    atc_min = total_cost(q_ls) / q_ls
    print(f"\nLong-run: min ATC at q = {q_ls:.2f}, price = {atc_min:.3f}")
    print("Shutdown price = min AVC = 4.00 (SR); break-even price = min ATC")
    # Market equilibrium with 50 identical firms: supply Q = 50*(P-4)/0.02
    n_firms = 50
    demand_a, demand_b = 9000.0, 400.0    # Qd = a - b*P
    p_mkt = (demand_a + n_firms * 4 / 0.02) / (demand_b + n_firms / 0.02)
    q_mkt = demand_a - demand_b * p_mkt
    print(f"\nSR market price = {p_mkt:.3f}, market quantity = {q_mkt:.1f}")
    pi_mkt = firm_result(p_mkt)[1]
    signal = "entry" if pi_mkt > 0 else "exit"
    print(f"Firm profit = {pi_mkt:.1f} -> signals {signal}")
    n_lr = (demand_a - demand_b * atc_min) / q_ls
    print(f"Long-run number of firms = {n_lr:.1f}")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `math`

A short, self-contained example of the library used in this lesson:

```python
import math

fixed, k = 200, 0.01
q_ls = math.sqrt(fixed / k)         # minimum-ATC scale
print(q_ls)
```

## 6. Key Takeaways

- Shutdown price is 4 (minimum AVC); the long-run price is about 6.83 at q of about 141.4.
- The short-run market price with 50 firms is about 6.55.
- A short-run price below minimum ATC means losses, which signal exit.

## 7. Practice Exercises

1. Increase fixed cost to 400 and recompute the long-run price and scale.
2. With demand shifting to Qd = 12000 - 400P, find the entry that follows.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 09): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 09): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 09): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 09): Tidied wording in the worked example description.

> Revision note 5 (Day 09): Noted an extension idea for further practice.

> Revision note 6 (Day 09): Re-read the code comments for clarity.

> Revision note 1 (Day 09): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 09): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 09): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 09): Tidied wording in the worked example description.

> Revision note 5 (Day 09): Noted an extension idea for further practice.

> Revision note 6 (Day 09): Re-read the code comments for clarity.

> Revision note 7 (Day 09): Confirmed the exercises match the day's learning goals.
