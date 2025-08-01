# Economics-for-Engineers-Quantitative-Analysis

A 31-day, undergraduate-level course in **Engineering Economics and Managerial Economics** for B.Tech students, covering **1 August 2025 to 31 August 2025**. Every day pairs the economic theory and exact formulas with a short Python model, so students can move from the equation to a number they can defend.

## What You Will Learn

- Microeconomics: scarcity, supply and demand, elasticity, surplus, consumer choice, production, costs, market structures and game theory
- Cost-volume-profit and break-even analysis
- Engineering project appraisal: time value of money, equivalence factors, gradients, NPV, IRR, payback, profitability index, benefit-cost ratio
- Depreciation, replacement analysis, make-vs-buy, CapEx vs OpEx, inflation-adjusted analysis and risk analysis
- Macroeconomics: GDP, inflation, monetary policy, fiscal policy, international trade, and behavioural economics
- A capstone appraisal toolkit combining NPV, IRR and BCR

## Repository Structure

```
Economics-for-Engineers-Quantitative-Analysis/
├── README.md
├── repo_metadata.json
├── requirements.txt
├── backdate_commit_pipeline.py
├── Day-01/ ... Day-31/
│   ├── README.md        (principles, formulas, code, exercises)
│   ├── econ_model.py    (worked numerical solution)
│   └── metadata.json    (day, date, topic, commit messages)
```

## 31-Day Curriculum

| Day | Date | Folder | Topic |
|-----|------|--------|-------|
| 01 | 2025-08-01 | [Day-01](Day-01/README.md) | Scarcity, Opportunity Cost, Marginal Analysis & Production Possibility Frontier |
| 02 | 2025-08-02 | [Day-02](Day-02/README.md) | Law of Demand, Law of Supply & Market Equilibrium Price Solver |
| 03 | 2025-08-03 | [Day-03](Day-03/README.md) | Price, Income & Cross Elasticity of Demand ($E_d = \frac{\%\Delta Q}{\%\Delta P}$) |
| 04 | 2025-08-04 | [Day-04](Day-04/README.md) | Consumer Surplus, Producer Surplus & Deadweight Loss of Taxation |
| 05 | 2025-08-05 | [Day-05](Day-05/README.md) | Theory of Consumer Choice — Utility Maximization & Indifference Curves |
| 06 | 2025-08-06 | [Day-06](Day-06/README.md) | Production Functions — Short-Run Law of Diminishing Returns & Cobb-Douglas |
| 07 | 2025-08-07 | [Day-07](Day-07/README.md) | Cost Concepts — Fixed, Variable, Sunk, Marginal & Average Cost Curves |
| 08 | 2025-08-08 | [Day-08](Day-08/README.md) | Break-Even Analysis & Cost-Volume-Profit (CVP) Margin of Safety |
| 09 | 2025-08-09 | [Day-09](Day-09/README.md) | Perfect Competition — Short-Run Shutdown Point & Long-Run Equilibrium |
| 10 | 2025-08-10 | [Day-10](Day-10/README.md) | Monopoly, Price Discrimination (1st, 2nd, 3rd Degree) & Lerner Index |
| 11 | 2025-08-11 | [Day-11](Day-11/README.md) | Monopolistic Competition & Oligopoly (Cournot Duopoly & Kinked Demand) |
| 12 | 2025-08-12 | [Day-12](Day-12/README.md) | Game Theory for Engineers — Payoff Matrices, Dominant Strategies & Nash Equilibrium |
| 13 | 2025-08-13 | [Day-13](Day-13/README.md) | Time Value of Money — Simple vs. Compound Interest & Nominal vs. Effective Rates |
| 14 | 2025-08-14 | [Day-14](Day-14/README.md) | Cash Flow Diagrams & Equivalence Factors ($F/P, P/F, F/A, P/A, A/P, A/F$) |
| 15 | 2025-08-15 | [Day-15](Day-15/README.md) | Arithmetic & Geometric Gradient Cash Flow Series |
| 16 | 2025-08-16 | [Day-16](Day-16/README.md) | Net Present Value (NPV) & Future Worth Comparison of Engineering Alternatives |
| 17 | 2025-08-17 | [Day-17](Day-17/README.md) | Internal Rate of Return (IRR) & Incremental IRR Analysis (`scipy.optimize.brentq`) |
| 18 | 2025-08-18 | [Day-18](Day-18/README.md) | Payback Period, Discounted Payback & Profitability Index (PI) |
| 19 | 2025-08-19 | [Day-19](Day-19/README.md) | Benefit-Cost Ratio (BCR) Analysis for Public Infrastructure Projects |
| 20 | 2025-08-20 | [Day-20](Day-20/README.md) | Depreciation Accounting — Straight-Line, Declining Balance & Sum-of-Years-Digits |
| 21 | 2025-08-21 | [Day-21](Day-21/README.md) | Equipment Replacement Analysis — Defender vs. Challenger Economic Service Life |
| 22 | 2025-08-22 | [Day-22](Day-22/README.md) | Make-vs-Buy Decisions & Cloud CapEx vs. OpEx Engineering Trade-Offs |
| 23 | 2025-08-23 | [Day-23](Day-23/README.md) | Inflation-Adjusted Cash Flows — Real vs. Nominal Interest Rates (Fisher Equation) |
| 24 | 2025-08-24 | [Day-24](Day-24/README.md) | Sensitivity Analysis, Scenario Modeling & Decision Trees Under Risk |
| 25 | 2025-08-25 | [Day-25](Day-25/README.md) | Macroeconomics — GDP Measurement (Expenditure, Income & Value-Added Approaches) |
| 26 | 2025-08-26 | [Day-26](Day-26/README.md) | Inflation Indices (CPI, WPI, GDP Deflator) & Unemployment Types |
| 27 | 2025-08-27 | [Day-27](Day-27/README.md) | Monetary Policy — Central Bank Repo Rates, Money Multiplier & Open Market Ops |
| 28 | 2025-08-28 | [Day-28](Day-28/README.md) | Fiscal Policy — Government Budgeting, Multiplier Effect & Crowding Out |
| 29 | 2025-08-29 | [Day-29](Day-29/README.md) | International Trade — Comparative Advantage, Exchange Rates & Balance of Payments |
| 30 | 2025-08-30 | [Day-30](Day-30/README.md) | Behavioral Economics — Loss Aversion, Sunk Cost Fallacy & Anchoring |
| 31 | 2025-08-31 | [Day-31](Day-31/README.md) | Capstone — Automated Engineering Project Appraisal & NPV/IRR/BCR Toolkit |

## Getting Started

1. Install Python 3.9 or newer.
2. Install the dependencies: `pip install -r requirements.txt` (the `math`, `statistics`, `json` and `dataclasses` modules ship with Python).
3. Open a day's `README.md`, read the theory and formulas, then run `python econ_model.py` inside that folder.
4. Attempt the practice exercises by modifying the inputs in the script.

## Backdated Commit Pipeline

`backdate_commit_pipeline.py` builds a Git history that follows the August 2025 schedule.

1. Create an **empty** repository on GitHub and copy its URL.
2. From this folder run `python backdate_commit_pipeline.py`.
3. Enter the repository URL, the minimum commits per day (default 2) and the maximum (default 5).
4. The script commits Day-01 to Day-31 with daytime timestamps in the +05:30 timezone, prints a summary table and asks `Push all commits to origin main now? [y/N]`.

Use it only for your own repository and be transparent that the commit dates reflect a planned schedule.

## Conventions

- Currency amounts are in Indian rupees (Rs); 1 lakh = 100,000 and 1 crore = 10,000,000.
- Cash flows occur at the end of each period unless stated otherwise.
- MARR means the minimum attractive rate of return.
