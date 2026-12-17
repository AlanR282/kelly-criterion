# Bet Sizing and the Kelly Criterion

**How much of your wealth should you bet when you have an edge, and what changes when you have to estimate that edge from limited data?**

This project derives the Kelly criterion and uses Monte Carlo simulation in Python to study the trade-off between long-run growth and drawdowns, and how estimation error in the edge affects optimal bet size.

## Key findings

- For a bet that wins with probability 55% at even money, the Kelly fraction is **10% of wealth** per bet.
- Betting **twice** the Kelly fraction gives roughly **zero long-run growth** despite a genuine edge: the median final wealth after 1,000 bets was 0.87, compared with 150 at full Kelly.
- Full Kelly maximises growth but is volatile: **every** simulated full-Kelly path suffered a drawdown of more than 50% from its peak at some point.
- **Mean** final wealth keeps rising as bets get larger, while **median** wealth collapses. A few extremely lucky paths drive the average up, but a typical bettor goes broke.
- When the edge is estimated from only 50 past bets, full Kelly has **negative** average growth, because overestimating the edge leads to overbetting. Half Kelly retains about half of the possible growth, and full Kelly only overtakes half Kelly once around 1,000 past observations are available.

## Setup

A bet wins with probability $p$ and pays $b$ to 1. Staking a fraction $f$ of wealth each time, wealth is multiplied by $(1 + bf)$ after a win and $(1 - f)$ after a loss. The expected log-growth per bet is

$$g(f) = p \log(1 + bf) + (1 - p)\log(1 - f).$$

Setting $g'(f) = 0$ gives the Kelly fraction

$$f^* = p - \frac{1 - p}{b}.$$

## Method

1. **Growth curve.** Plot $g(f)$ to show its asymmetry: underbetting costs little growth, while overbetting is penalised heavily.
2. **Simulation.** Simulate 5,000 bettors over 1,000 bets each at 0.25×, 0.5×, 1×, 1.5×, 2× and 3× the Kelly fraction. Record median and mean final wealth, probability of ending below the starting wealth, and maximum drawdown.
3. **Estimation error.** Estimate $p$ from $n$ past bets ($n$ = 50, 200, 1,000, 5,000), bet full or half Kelly using the estimate, and evaluate the resulting growth rate under the true $p$ (20,000 trials per $n$).

## Results

| Fraction of Kelly | Median final wealth | P(end below start) | P(drawdown > 50%) |
|---|---|---|---|
| 0.5× | 43 | 1% | 86% |
| 1× | 150 | 6% | 100% |
| 2× | 0.87 | 52% | 100% |
| 3× | ≈ 0 | 96% | 100% |

| Past bets used to estimate $p$ | Full Kelly (% of optimal growth) | Half Kelly (% of optimal growth) |
|---|---|---|
| 50 | −38% | 52% |
| 200 | 56% | 66% |
| 1,000 | 90% | 72% |
| 5,000 | 98% | 74% |

![Growth rate and simulated wealth paths](kelly_results.png)

## How to run

```bash
pip install -r requirements.txt
python kelly.py
```

The script prints both results tables and saves `kelly_results.png`. The random seed is fixed, so results are reproducible.

## Limitations and extensions

- Bets are assumed independent, with a constant win probability and payout. Real trading opportunities vary over time.
- Simulated means are unstable for large bet sizes because they are dominated by rare paths. Medians and probabilities are more reliable.
- Possible extensions: the continuous-time Kelly leverage $(\mu - r)/\sigma^2$ estimated on equity index data; several simultaneous bets; a Bayesian estimate of $p$ that accounts for uncertainty directly.

## References

- Kelly, J. L. (1956). A New Interpretation of Information Rate. *Bell System Technical Journal*, 35(4).
- Thorp, E. O. (2006). The Kelly Criterion in Blackjack, Sports Betting, and the Stock Market. In *Handbook of Asset and Liability Management*, Vol. 1.
- MacLean, L. C., Thorp, E. O. & Ziemba, W. T. (eds.) (2011). *The Kelly Capital Growth Investment Criterion*. World Scientific.

## Author

Alan Rynkiewicz, BSc Mathematics with Economics, London School of Economics
