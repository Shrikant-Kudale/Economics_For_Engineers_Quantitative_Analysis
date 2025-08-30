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
