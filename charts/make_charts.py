#!/usr/bin/env python3
"""Render the 2024 EMA parameter sweep as heatmaps.

Reads the CSVs recovered from BackTest.numbers and BackTest V1.numbers and writes one
PNG per instrument plus two overview figures into charts/.

Colour is diverging and centred on zero: red is a losing parameter set, blue is a
winning one. The scale is symmetric-log so that a -99,000 account wipe and a +300
scratch are both legible on the same figure.

    python3 charts/make_charts.py

Written in 2026 as part of the archive reconstruction. It is not original 2024 work.
"""
import os, sys
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import SymLogNorm

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = HERE

TF = ["5 min", "15 min", "30 min", "1 H", "4 H", "D"]
EMA = [233, 200, 144, 100, 89, 55, 50, 34]
NA = ["–", "—", "-"]


def load(name):
    d = pd.read_csv(os.path.join(ROOT, "data", name), na_values=NA)
    for c in ("net_profit", "gross_profit", "num_trades", "avg_profit", "avg_loss", "slow_EMA"):
        d[c] = pd.to_numeric(d[c], errors="coerce")
    return d


def grid(d, instrument):
    g = pd.DataFrame(index=TF, columns=EMA, dtype=float)
    s = d[d.instrument == instrument]
    for _, r in s.iterrows():
        if r.timeframe in g.index and r.slow_EMA in g.columns:
            g.loc[r.timeframe, int(r.slow_EMA)] = r.net_profit
    return g


def draw(ax, g, title):
    v = np.nanmax(np.abs(g.values.astype(float))) if np.isfinite(g.values.astype(float)).any() else 1.0
    norm = SymLogNorm(linthresh=500, vmin=-v, vmax=v, base=10)
    m = np.ma.masked_invalid(g.values.astype(float))
    cmap = plt.get_cmap("RdBu").copy()
    cmap.set_bad("#e8e8e8")
    im = ax.imshow(m, cmap=cmap, norm=norm, aspect="auto")
    ax.set_xticks(range(len(g.columns)), [str(c) for c in g.columns])
    ax.set_yticks(range(len(g.index)), list(g.index))
    ax.set_xlabel("slow EMA period")
    ax.set_title(title, fontsize=11, pad=8)
    for i in range(g.shape[0]):
        for j in range(g.shape[1]):
            val = g.values[i, j]
            if not np.isfinite(val):
                ax.text(j, i, "n/r", ha="center", va="center", fontsize=6.5, color="#888")
                continue
            txt = f"{val/1000:+.0f}k" if abs(val) >= 1000 else f"{val:+.0f}"
            shade = abs(norm(val) - 0.5) * 2
            ax.text(j, i, txt, ha="center", va="center", fontsize=7,
                    color="white" if shade > 0.55 else "black")
    return im


def per_instrument(d, tag, subtitle):
    for inst in sorted(d.instrument.unique()):
        g = grid(d, inst)
        fig, ax = plt.subplots(figsize=(8.2, 3.6))
        im = draw(ax, g, f"{inst} — net profit on a $100,000 account")
        fig.colorbar(im, ax=ax, label="net profit (USD, symlog)")
        fig.suptitle(subtitle, fontsize=8.5, y=0.99, color="#555")
        fig.tight_layout(rect=(0, 0, 1, 0.96))
        p = os.path.join(OUT, f"{tag}-{inst.replace(' ', '').replace('&', '')}.png")
        fig.savefig(p, dpi=150)
        plt.close(fig)
        print("wrote", os.path.basename(p))


def overview(d, tag, subtitle):
    insts = sorted(d.instrument.unique())
    fig, axes = plt.subplots(3, 2, figsize=(15, 11))
    for ax, inst in zip(axes.ravel(), insts):
        im = draw(ax, grid(d, inst), inst)
        fig.colorbar(im, ax=ax, fraction=0.046)
    fig.suptitle(subtitle, fontsize=12)
    fig.tight_layout(rect=(0, 0, 1, 0.965))
    p = os.path.join(OUT, f"{tag}-overview.png")
    fig.savefig(p, dpi=140)
    plt.close(fig)
    print("wrote", os.path.basename(p))


def survivors(d):
    """How much of the grid is above water, by timeframe."""
    r = d.groupby("timeframe", observed=True).net_profit.agg(
        cells="size", profitable=lambda s: int((s > 0).sum()), best="max", worst="min")
    r = r.reindex(TF)
    fig, ax = plt.subplots(figsize=(8.2, 3.4))
    x = np.arange(len(r))
    ax.bar(x, r.cells, color="#d8d8d8", label="parameter sets tested")
    ax.bar(x, r.profitable, color="#3b6fb0", label="net profit > 0")
    for i, (c, p) in enumerate(zip(r.cells, r.profitable)):
        ax.text(i, c + 0.6, f"{p}/{int(c)}", ha="center", fontsize=8)
    ax.set_xticks(x, list(r.index))
    ax.set_ylabel("parameter sets")
    ax.set_title("Most of the grid loses money\nBackTest.numbers, 2024-02-14 — 288 parameter sets, 66 profitable", fontsize=10)
    ax.legend(frameon=False, fontsize=8)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    p = os.path.join(OUT, "survivors-by-timeframe.png")
    fig.savefig(p, dpi=150)
    plt.close(fig)
    print("wrote", os.path.basename(p))


if __name__ == "__main__":
    bt = load("backtest-2024-02-14.csv")
    sub = ("$100,000 / 1 lot / no SL / no TP / 2021-01-01 to 2023-12-21 / data quality 83% / "
           "Ultimatetrendfollowing 8/21/?")
    per_instrument(bt, "net-profit", sub)
    overview(bt, "net-profit", "EMA parameter sweep, net profit on $100,000 — " + sub)
    survivors(bt)

    v1 = load("backtest-v1-2024-02-13.csv")
    v1 = v1[v1.config.str.contains("no SL", na=False) & v1.config.str.contains("Triple EMAs", na=False)]
    overview(v1, "v1-triple-emas-nosl",
             "BackTest V1, the abandoned wider grid — Triple EMAs 8/21/?, no SL / no TP\n"
             "grey 'n/r' cells were never run")
