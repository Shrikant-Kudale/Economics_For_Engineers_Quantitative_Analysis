"""Day 31 - Capstone: Automated Engineering Project Appraisal (NPV/IRR/BCR)."""
from dataclasses import dataclass
from scipy.optimize import brentq


@dataclass
class Project:
    name: str
    benefits: list        # benefit stream, index 0 = year 0
    costs: list           # cost stream including the initial investment

    @property
    def flows(self):
        return [b - c for b, c in zip(self.benefits, self.costs)]


def build(name, invest, benefit, om, years, salvage=0.0):
    benefits = [0.0] + [benefit] * years
    benefits[-1] += salvage
    return Project(name, benefits, [invest] + [om] * years)


def npv(rate, flows):
    return sum(cf / (1 + rate) ** t for t, cf in enumerate(flows))


def irr(flows):
    try:
        return brentq(lambda r: npv(r, flows), -0.95, 5.0)
    except ValueError:
        return float("nan")


def payback(flows, rate=0.0):
    cum = 0.0
    for t, cf in enumerate(flows):
        pv = cf / (1 + rate) ** t
        prev, cum = cum, cum + pv
        if t > 0 and prev < 0 <= cum:
            return t - 1 + (-prev) / pv
    return float("nan")


def appraise(p, rate):
    f, n = p.flows, len(p.flows) - 1
    value = npv(rate, f)
    return {"NPV": value, "IRR": irr(f), "PB": payback(f), "DPB": payback(f, rate),
            "PI": 1 + value / -f[0], "BCR": npv(rate, p.benefits) / npv(rate, p.costs),
            "EAW": value * rate * (1 + rate) ** n / ((1 + rate) ** n - 1)}


def main():
    rate = 0.12
    projects = [build("Rooftop solar", 5_000_000, 1_300_000, 150_000, 10, 400_000),
                build("Water treatment", 8_000_000, 2_100_000, 400_000, 10),
                build("Robotic line", 6_500_000, 1_900_000, 500_000, 10, 600_000)]
    results = {p.name: appraise(p, rate) for p in projects}
    print(f"MARR = {rate:.0%}")
    print(f"{'Project':16s}{'NPV':>12s}{'IRR':>8s}{'PB':>6s}{'DPB':>6s}"
          f"{'PI':>6s}{'BCR':>6s}{'EAW':>11s}")
    for name, r in results.items():
        print(f"{name:16s}{r['NPV']:12,.0f}{r['IRR']:8.2%}{r['PB']:6.2f}"
              f"{r['DPB']:6.2f}{r['PI']:6.2f}{r['BCR']:6.2f}{r['EAW']:11,.0f}")
        ok = r["NPV"] > 0 and r["IRR"] > rate and r["BCR"] > 1
        print(f"  -> {'ACCEPT' if ok else 'REJECT'} on NPV, IRR and BCR criteria")
    best = max(results, key=lambda k: results[k]["NPV"])
    print(f"\nHighest NPV: {best}")
    solar, robot = projects[0].flows, projects[2].flows
    inc = [b - a for a, b in zip(solar, robot)]
    print(f"Incremental IRR (Robotic line - Rooftop solar) = {irr(inc):.2%}")
    best_flows = next(p.flows for p in projects if p.name == best)
    for r in (0.08, 0.12, 0.16):
        print(f"  NPV of {best} at {r:.0%} = Rs {npv(r, best_flows):,.0f}")


if __name__ == "__main__":
    main()
