"""Rank 2027 fashion trends from published evidence.  Run: python model.py"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).parent
# Judgment calls, not fitted values. Change them and re-run.
WEIGHTS = {"runway": 0.45, "forecast": 0.20, "search": 0.20, "history": 0.15}


def load():
    d = HERE / "data"
    trends, sources, evidence, search = (
        pd.read_csv(d / f"{n}.csv") for n in ("trends", "sources", "evidence", "search_growth"))
    for name, bad in {
        "unknown trend": set(evidence.trend) | set(search.trend),
        "unknown source": set(evidence.source_id),
    }.items():
        known = set(trends.trend) if "trend" in name else set(sources.source_id)
        if bad - known:
            raise ValueError(f"{name}: {sorted(bad - known)}")
    if not evidence.strength.isin([0.5, 1.0]).all():
        raise ValueError("strength must be 0.5 (mentioned) or 1 (named trend)")
    if evidence.duplicated(["trend", "source_id"]).any():
        raise ValueError("duplicate trend/source rows in evidence.csv")
    return trends, sources, evidence.merge(sources, on="source_id"), search


def matrix(ev, sources, trends, role, key):
    """Trend x key table; several articles by one publisher count once (max)."""
    cols = sources[sources.role == role][key].unique()
    return (ev[ev.role == role].pivot_table(index="trend", columns=key, values="strength", aggfunc="max")
            .reindex(index=trends.trend, columns=cols).fillna(0.0))


def features(trends, sources, ev, search):
    runway = matrix(ev, sources, trends, "runway", "publisher")
    history = matrix(ev, sources, trends, "history", "source_id")
    growth = np.log1p(search.groupby("trend").pct_growth.median() / 100)
    f = pd.DataFrame({
        "runway": runway.mean(axis=1),
        # Max, because WGSN and Pantone only forecast colours.
        "forecast": matrix(ev, sources, trends, "forecast", "publisher").max(axis=1),
        "search": (growth / growth.max()).reindex(trends.trend).fillna(0.0),
        "history": history.mean(axis=1),
    })
    return f, runway


def simulate(f, runway, n, seed):
    """Vary the weights and resample publishers to see how stable each rank is."""
    rng = np.random.default_rng(seed)
    w = rng.dirichlet(np.array(list(WEIGHTS.values())) * 20, n)
    picks = rng.integers(0, runway.shape[1], (n, runway.shape[1]))
    run = runway.to_numpy()[:, picks].mean(axis=2)                     # trend x sim
    rest = f[["forecast", "search", "history"]].to_numpy() @ w[:, 1:].T
    scores = 100 * (run * w[:, 0] + rest)
    # Tiny noise breaks ties at random instead of by row order.
    order = np.argsort(-(scores + rng.random(scores.shape) * 1e-6), axis=0)
    ranks = np.argsort(order, axis=0) + 1
    return scores, ranks


def chart(out, path, top=15):
    d = out.head(top)[::-1]
    ink, muted, blue = "#0b0b0b", "#52514e", "#2a78d6"
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(10, 7.4), facecolor="#fcfcfb")
    ax.set_facecolor("#fcfcfb")
    y = np.arange(len(d))
    ax.hlines(y, d.score_low, d.score_high, color=blue, alpha=0.3, lw=6)
    ax.scatter(d.score, y, s=80, color=blue, edgecolor="#fcfcfb", lw=2, zorder=3)
    for yi, hi, s in zip(y, d.score_high, d.score):
        ax.text(hi + 1.5, yi, f"{s:.0f}", va="center", color=muted, fontsize=10)
    ax.set_yticks(y, d.trend, color=ink, fontsize=11)
    ax.set_xlim(0, 100)
    ax.set_xlabel("Evidence score, 0 to 100 (not a probability)", color=muted)
    ax.grid(axis="x", color="#e1e0d9", lw=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, colors=muted)
    ax.tick_params(axis="y", labelcolor=ink)
    ax.spines[:].set_visible(False)
    fig.suptitle("2027 fashion trends with the strongest evidence", x=0.02, y=0.975,
                 ha="left", fontsize=16, weight="bold", color=ink)
    fig.text(0.02, 0.915, "Dot and number: score. Band: middle 80% of simulations with varied weights and publishers.",
             color=muted, fontsize=10)
    fig.tight_layout(rect=(0, 0, 1, 0.91))
    fig.savefig(path, dpi=160)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--sims", type=int, default=10_000)
    p.add_argument("--seed", type=int, default=2027)
    a = p.parse_args()
    trends, sources, ev, search = load()
    f, runway = features(trends, sources, ev, search)
    scores, ranks = simulate(f, runway, a.sims, a.seed)

    out = f.copy()
    out.insert(0, "category", trends.set_index("trend").category)
    out["score"] = 100 * sum(f[k] * w for k, w in WEIGHTS.items())
    out["score_low"], out["score_high"] = np.percentile(scores, [10, 90], axis=1)
    out["rank_low"], out["rank_high"] = np.percentile(ranks, [10, 90], axis=1).round().astype(int)
    out["top10_share"] = (ranks <= 10).mean(axis=1)
    out["status"] = np.where(f.history == 0, "new", "carryover")
    out = out.sort_values(["score", "trend"], ascending=[False, True]).reset_index()
    out.insert(0, "rank", out.index + 1)
    (HERE / "output").mkdir(exist_ok=True)
    out.round(3).to_csv(HERE / "output" / "predictions.csv", index=False)
    chart(out, HERE / "output" / "top_trends.png")
    print(out[["rank", "trend", "score", "rank_low", "rank_high", "top10_share", "status"]].round(2).to_string(index=False))
    rho = f.history.rank().corr(f.runway.rank())
    print(f"\n2026 coverage vs 2027 runway coverage, rank correlation: {rho:.2f} (n={len(f)}, descriptive only)")


if __name__ == "__main__":
    main()
