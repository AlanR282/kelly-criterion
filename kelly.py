import numpy as np
import matplotlib.pyplot as plt

SEED = 1
P = 0.55
B = 1.0
N_BETS = 1000
N_PATHS = 5000


def kelly_fraction(p, b):
    return p - (1-p) / b

def growth_rate (f, p, b):
    return p * np.log(1 + b * f) + (1 - p) * np.log(1 - f)

def simulate(f, p, b, n_bets, n_paths, rng):
    wins = rng.random((n_paths, n_bets)) < p
    factors = np.where(wins, 1 + b * f, 1 - f)
    paths = np.cumprod(factors, axis=1)
    return np.hstack([np.ones((n_paths, 1)), paths])

def max_drawdown(paths):
    peaks = np.maximum.accumulate(paths, axis=1)
    return (1 - paths / peaks).max(axis=1)

def main():
    rng = np.random.default_rng(SEED)
    f_star = kelly_fraction(P, B)
    print(f"Win probability {P}, payout {B}:1 -> Kelly fraction f* = {f_star:.3f}\n")

    multiples = [0.25, 0.5, 1.0, 1.5, 2.0, 3.0]
    print(f"{'Kelly x':>7} {'f':>6} {'g(f)':>8} {'median W':>10} {'mean W':>10}"
          f"{'P(lose)':>8} {'med DD':>7} {'P(DD>50%)':>10}")
    print("-" * 74)
    bands = {}
    for m in multiples:
        f = m * f_star
        paths = simulate(f, P, B, N_BETS, N_PATHS, rng)
        final = paths[:, -1]
        dd = max_drawdown(paths)
        print(f"{m:>7.2f} {f:>6.3f} {growth_rate(f, P, B):>8.5f}"
              f"{np.median(final):>10.3g} {final.mean():>10.3g} "
              f"{(final < 1).mean():>8.1%} {np.median(dd):>7.1%} {(dd > 0.5).mean():>10.1%}")
        if m in (0.5, 1.0, 2.0):
            bands[m] = np.percentile(paths, [10, 50, 90], axis=0)

    print("\nEstimated edge: average growth as % of the best possible g(f*)")
    print(f"{'past bets':>9} {'full kelly':>11} {'half kelly':>11} {'P(f > f*) full':>15}")
    print("-" * 50)
    g_best = growth_rate(f_star, P, B)
    n_trials = 20000
    for n_hist in [50, 200, 1000, 5000]:
        p_hat = rng.binomial(n_hist, P, n_trials) / n_hist
        f_full = np.clip(kelly_fraction(p_hat, B), 0, 0.99)
        f_half = 0.5 * f_full
        g_full = growth_rate(f_full, P, B).mean()
        g_half = growth_rate(f_half, P, B).mean()
        print(f"{n_hist:>9} {g_full / g_best:>11.0%} {g_half / g_best:>11.0%}"
              f"{(f_full > f_star).mean():>15.0%}")

    fig, axes = plt.subplots(1, 2, figsize=(13, 4.8))

    ax = axes[0]
    f_grid = np.linspace(0, 3 * f_star, 300)
    ax.plot(f_grid, growth_rate(f_grid, P, B))
    for m, style in [(0.5, ':'), (1.0, "-"), (2.0, "--")]:
        ax.axvline(m * f_star, color="grey", ls=style, label=f"{m}x Kelly")
    ax.axhline(0, color="black", lw=0.8)
    ax.set_xlabel("fraction of wealth bet, f")
    ax.set_ylabel("expected log-growth per bet, g(f)")
    ax.set_title("Growth rate vs. bet size")
    ax.legend()
    ax.grid(alpha=0.3)

    ax = axes[1]
    for (m, (lo, med, hi)), c in zip(bands.items(), ["C0", "C1", "C3"]):
        x = np.arange(len(med))
        ax.plot(x, med, color=c, label=f"{m}x Kelly (median)")
        ax.fill_between(x, lo, hi, color=c, alpha=0.15)
    ax.set_yscale("log")
    ax.set_xlabel("number of bets")
    ax.set_ylabel("wealth (log scale), start = 1")
    ax.set_title("Wealth paths: median and 10-90th percentile")
    ax.legend()
    ax.grid(alpha=0.3)

    fig.tight_layout()
    fig.savefig("kelly_results.png", dpi=150)
    print("\nSaved kelly_results.png")
    plt.show()

if __name__ == "__main__":
    main()




                      
                      
                      