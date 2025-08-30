# Day 30 - Behavioral Economics — Loss Aversion, Sunk Cost Fallacy & Anchoring

**Date:** 2025-08-30  |  **Library focus:** `statistics`  |  [Previous: Day-29](../Day-29/README.md)  |  [Next: Day-31](../Day-31/README.md)

## 1. Economic Principles

Behavioural economics documents systematic departures from the rational-agent model. Prospect theory says people evaluate gains and losses relative to a reference point, weigh losses about twice as heavily as equal gains (loss aversion) and distort probabilities. The sunk cost fallacy makes people finish failing projects to avoid realising a loss. Anchoring pulls estimates toward an arbitrary initial number, and present bias overweights immediate rewards.

## 2. Key Mathematical Formulas

$$v(x) = \begin{cases} x^{\alpha} & x \ge 0 \\ -\lambda(-x)^{\beta} & x < 0 \end{cases} \qquad \lambda \approx 2.25,\ \alpha = \beta \approx 0.88$$

$$w(p) = \frac{p^{\gamma}}{\left(p^{\gamma} + (1-p)^{\gamma}\right)^{1/\gamma}} \qquad V = \sum_k w(p_k)\,v(x_k)$$

$$\text{Anchored estimate} = (1 - \omega)\,\text{True} + \omega\,\text{Anchor}$$

$$\text{Quasi-hyperbolic: } U_t = \beta\,\delta^t\,x \ (t > 0)$$

## 3. Worked Numerical Problem

Evaluate gains and losses with the prospect-theory value function, test a favourable coin-flip gamble that most people reject, contrast the rational incremental decision on a half-built project with the sunk-cost framing, simulate anchoring with high and low anchors and compute present-biased discounting.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 30 - Behavioural Economics: Loss Aversion, Sunk Cost and Anchoring."""
import statistics

ALPHA, BETA, LAMBDA = 0.88, 0.88, 2.25      # Tversky-Kahneman estimates


def prospect_value(x):
    """v(x) = x^a for gains; v(x) = -lambda (-x)^b for losses."""
    return x ** ALPHA if x >= 0 else -LAMBDA * (-x) ** BETA


def weight(p, gamma=0.61):
    """Probability weighting w(p) = p^g / (p^g + (1-p)^g)^(1/g)."""
    return p ** gamma / (p ** gamma + (1 - p) ** gamma) ** (1 / gamma)


def prospect_utility(outcomes):
    """outcomes = [(probability, change in wealth), ...]."""
    return sum(weight(p) * prospect_value(x) for p, x in outcomes)


def expected_value(outcomes):
    return sum(p * x for p, x in outcomes)


def anchored_estimate(true_value, anchor, anchor_weight):
    return (1 - anchor_weight) * true_value + anchor_weight * anchor


def main():
    gain, loss = prospect_value(10000), prospect_value(-10000)
    print(f"v(+10,000) = {gain:,.0f}; v(-10,000) = {loss:,.0f}; ratio = {abs(loss / gain):.2f}")
    gamble = [(0.5, 12000), (0.5, -10000)]
    print(f"Coin flip +12,000 / -10,000: EV = {expected_value(gamble):,.0f}, "
          f"prospect utility = {prospect_utility(gamble):,.0f}")
    print("Typical decision:", "accept" if prospect_utility(gamble) > 0 else "reject")
    # Sunk cost: Rs 50 lakh spent, Rs 20 lakh more needed, Rs 15 lakh benefit left
    sunk, remaining_cost, remaining_benefit = 5_000_000, 2_000_000, 1_500_000
    incremental = remaining_benefit - remaining_cost
    print(f"\nIncremental NPV of finishing = Rs {incremental:,.0f} -> "
          f"{'continue' if incremental > 0 else 'STOP'}")
    print(f"Felt pain of 'realising' the sunk loss = {prospect_value(-sunk):,.0f}; "
          f"of the extra loss = {prospect_value(incremental):,.0f}")
    # Anchoring: true value 600, anchor pulls estimates with weight 0.3
    high = [anchored_estimate(600, 900, 0.3) + d for d in (-15, 0, 12, 20)]
    low = [anchored_estimate(600, 300, 0.3) + d for d in (-12, 0, 15, -8)]
    print(f"\nMean estimate with high anchor = {statistics.mean(high):.1f}")
    print(f"Mean estimate with low anchor  = {statistics.mean(low):.1f} "
          f"(st.dev {statistics.stdev(low):.1f})")
    # Present bias: quasi-hyperbolic discounting of Rs 10,000
    beta, delta = 0.7, 0.97
    for months in (0, 1, 6, 12):
        factor = 1.0 if months == 0 else beta * delta ** months
        print(f"  Rs 10,000 in {months:2d} months feels like Rs {10000 * factor:,.0f}")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `statistics`

A short, self-contained example of the library used in this lesson:

```python
import statistics

high_anchor = [690, 705, 672, 710]
low_anchor = [510, 498, 525, 505]
print(statistics.mean(high_anchor) - statistics.mean(low_anchor))
```

## 6. Key Takeaways

- A Rs 10,000 loss feels roughly 2.25 times as large as a Rs 10,000 gain.
- The 12,000 / -10,000 coin flip has positive expected value but negative prospect utility, so it is rejected.
- The finishing decision depends only on future benefit versus future cost; the sunk Rs 50 lakh is irrelevant.

## 7. Practice Exercises

1. Find the gain needed in a 50/50 bet against a Rs 10,000 loss to make prospect utility positive.
2. Design a pricing page that uses anchoring ethically and explain the safeguards.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 30): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 30): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 30): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 30): Tidied wording in the worked example description.

> Revision note 5 (Day 30): Noted an extension idea for further practice.

> Revision note 1 (Day 30): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 30): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 30): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 30): Tidied wording in the worked example description.

> Revision note 5 (Day 30): Noted an extension idea for further practice.

> Revision note 6 (Day 30): Re-read the code comments for clarity.

> Revision note 7 (Day 30): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 30): Polished the key takeaways section.

> Revision note 9 (Day 30): Reviewed the formulas and units for consistency.
