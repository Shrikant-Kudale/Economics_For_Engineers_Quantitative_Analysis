"""Day 01 - Scarcity, Opportunity Cost, Marginal Analysis and PPF."""
import math
import numpy as np

# A workshop has 480 machine-hours per week.
HOURS = 480
HOURS_PER_MOTOR = 4      # hours to build one motor
HOURS_PER_PUMP = 8       # hours to build one pump


def opportunity_cost(give_up_units, gain_units):
    """Units of the forgone good per unit of the good gained."""
    return give_up_units / gain_units


def ppf_pumps(motors, max_motors=120, max_pumps=60):
    """Concave (elliptical) PPF: (x/a)^2 + (y/b)^2 = 1 -> y."""
    return max_pumps * math.sqrt(max(0.0, 1 - (motors / max_motors) ** 2))


def marginal_decision(marginal_benefit, marginal_cost):
    """Marginal rule: do one more unit while MB >= MC."""
    return "Produce more" if marginal_benefit >= marginal_cost else "Stop"


def main():
    max_motors = HOURS / HOURS_PER_MOTOR
    max_pumps = HOURS / HOURS_PER_PUMP
    print(f"Max motors = {max_motors:.0f}, max pumps = {max_pumps:.0f}")
    oc = opportunity_cost(max_pumps, max_motors)
    print(f"OC of 1 motor (linear PPF) = {oc:.2f} pumps")
    print("\nConcave PPF points (motors -> pumps):")
    for x in np.linspace(0, max_motors, 7):
        y = ppf_pumps(x, max_motors, max_pumps)
        print(f"  {x:6.1f} motors -> {y:6.2f} pumps")
    # Marginal opportunity cost between two points on the concave PPF
    y1 = ppf_pumps(60, max_motors, max_pumps)
    y2 = ppf_pumps(90, max_motors, max_pumps)
    moc = (y1 - y2) / (90 - 60)
    print(f"\nMarginal OC from 60->90 motors = {moc:.3f} pumps per motor")
    print("MB=Rs 900, MC=Rs 750 ->", marginal_decision(900, 750))
    print("MB=Rs 600, MC=Rs 750 ->", marginal_decision(600, 750))
    print("Point (110 motors, 40 pumps) feasible?",
          40 <= ppf_pumps(110, max_motors, max_pumps))


if __name__ == "__main__":
    main()
