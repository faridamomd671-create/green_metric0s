"""Green Metrics - Python version of the Power BI dashboard.

Usage:  python green_metrics.py [--country Egypt] [--year 2024]
Needs:  pip install pandas matplotlib
Output: green_metrics_dashboard.png  (+ KPI summary printed in the terminal)
"""
import argparse
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

BASE = Path(__file__).parent
PEERS = ["Egypt", "Morocco", "Saudi Arabia", "Algeria", "South Africa", "World"]
BG, PANEL, BORDER = "#161915", "#1A2016", "#2B3524"
LIME, OLIVE, GREY, TXT, MUTED, RED = "#C8F542", "#3F4B2D", "#5F6B6D", "#E8F0D8", "#8F9A80", "#F07870"


def load():
    fact = pd.read_csv(BASE / "data" / "fact_energy.csv")
    target = int(pd.read_csv(BASE / "data" / "targets.csv")["renewables_target_pct"].iloc[0])
    return fact, target


# ---- the Power BI measures, as functions --------------------------------
def kpis(fact, country, year):
    d = fact[(fact.country == country) & (fact.year == year)]
    return dict(
        total_energy=d.primary_energy_consumption.sum(),       # SUM
        renewables=d.renewables_share_elec.mean(),             # AVERAGE
        fossil=d.fossil_share_elec.mean(),
        carbon=d.carbon_intensity_elec.mean(),
        per_capita=d.energy_per_capita.mean(),
    )


def yoy(fact, country, year):
    cur, prev = kpis(fact, country, year), kpis(fact, country, year - 1)
    pct = lambda a, b: (a - b) / b if b else float("nan")
    return dict(
        energy=pct(cur["total_energy"], prev["total_energy"]),
        renewables_pt=cur["renewables"] - prev["renewables"],
        renewables_pct=pct(cur["renewables"], prev["renewables"]),
        fossil=pct(cur["fossil"], prev["fossil"]),
        carbon=pct(cur["carbon"], prev["carbon"]),
    )


# ---- drawing helpers -----------------------------------------------------
def panel(fig, x, y, w, h, fill=PANEL, edge=BORDER):
    fig.add_artist(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.012",
                                  transform=fig.transFigure, fc=fill, ec=edge, lw=1, zorder=0))


def style(ax):
    ax.set_facecolor(PANEL)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(colors=MUTED, labelsize=8, length=0)


def arrow(v, good_up=True, pt=False):
    up = v > 0
    good = up == good_up
    s = f"{'▲' if up else '▼'} {abs(v):.1f}{' pt' if pt else '%'}"
    return s, (LIME if good else RED)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--country", default="Egypt")
    ap.add_argument("--year", type=int, default=2024)
    a = ap.parse_args()
    fact, target = load()
    k, g = kpis(fact, a.country, a.year), yoy(fact, a.country, a.year)
    series = (fact[(fact.country == a.country) & fact.year.between(2015, 2024)]
              .groupby("year").renewables_share_elec.mean())

    print(f"{a.country} {a.year}: energy={k['total_energy']:.0f} TWh, renewables={k['renewables']:.1f}%, "
          f"fossil={k['fossil']:.1f}%, carbon={k['carbon']:.0f} g/kWh, "
          f"target progress={k['renewables']/target:.0%} of {target}%")

    fig = plt.figure(figsize=(19.2, 10.8), facecolor=BG)
    fig.text(0.04, 0.945, "Green Metrics · Overview", color="white", fontsize=24, fontweight="bold")
    fig.text(0.04, 0.915, f"{a.country} energy, renewables & carbon insights · 2000-2024", color=MUTED, fontsize=11)

    # KPI cards
    cards = [("TOTAL PRIMARY ENERGY", f"{k['total_energy']:,.0f}", "TWh", arrow(g["energy"] * 100, False)),
             ("RENEWABLES SHARE", f"{k['renewables']:.1f}", "%", arrow(g["renewables_pt"], True, True)),
             ("FOSSIL SHARE", f"{k['fossil']:.1f}", "%", arrow(-g["renewables_pt"], False, True)),
             ("CARBON INTENSITY", f"{k['carbon']:.0f}", "gCO₂/kWh", arrow(g["carbon"] * 100, False))]
    for i, (lab, val, unit, (delta, col)) in enumerate(cards):
        x = 0.04 + i * 0.2385
        panel(fig, x, 0.74, 0.2285, 0.145)
        fig.text(x + 0.012, 0.855, lab, color=MUTED, fontsize=9)
        fig.text(x + 0.012, 0.785, val, color="white", fontsize=28, fontweight="bold")
        fig.text(x + 0.012 + 0.012 * (len(val) + 1), 0.790, unit, color=MUTED, fontsize=10)
        fig.text(x + 0.012, 0.753, delta, color=col, fontsize=11, fontweight="bold")

    # Key metrics
    panel(fig, 0.04, 0.31, 0.19, 0.40)
    fig.text(0.052, 0.675, "Key metrics", color="white", fontsize=14, fontweight="bold")
    km = [("Renewables share YoY", *arrow(g["renewables_pt"], True, True)),
          ("Carbon intensity YoY", *arrow(g["carbon"] * 100, False)),
          ("Energy per capita", f"{k['per_capita']/1000:.1f} MWh", TXT),
          (f"{target and 2030} target progress", f"{k['renewables']/target:.0%} of {target}%", LIME)]
    for i, (lab, val, col) in enumerate(km):
        y = 0.61 - i * 0.075
        fig.text(0.052, y + 0.025, lab, color=MUTED, fontsize=9)
        fig.text(0.052, y - 0.005, val, color=col, fontsize=14, fontweight="bold")

    # Renewables by year
    panel(fig, 0.24, 0.31, 0.385, 0.40)
    ax = fig.add_axes([0.255, 0.335, 0.36, 0.30]); style(ax)
    fig.text(0.252, 0.675, "Renewables share of electricity by year (%)", color="white", fontsize=12, fontweight="bold")
    ax.bar(series.index, series.values, color=[LIME if y == a.year else OLIVE for y in series.index], width=0.7)
    ax.set_xticks(series.index); ax.set_yticks([])
    for x, v in series.items():
        if x == a.year: ax.text(x, v + 0.3, f"{v:.1f}%", ha="center", color=LIME, fontsize=9, fontweight="bold")

    # Donut
    panel(fig, 0.64, 0.31, 0.32, 0.40)
    ax = fig.add_axes([0.66, 0.33, 0.28, 0.32]); style(ax)
    fig.text(0.652, 0.675, f"Energy mix ({a.year})", color="white", fontsize=12, fontweight="bold")
    ax.pie([k["fossil"], k["renewables"]], colors=[GREY, LIME], startangle=90, counterclock=False,
           wedgeprops=dict(width=0.32, edgecolor=PANEL), labels=["Fossil fuels", "Renewables"],
           textprops=dict(color=TXT, fontsize=9))
    ax.text(0, 0, f"{k['fossil']:.1f}%\nfossil", ha="center", va="center", color="white", fontsize=14, fontweight="bold")

    # Insight
    panel(fig, 0.04, 0.04, 0.19, 0.245, fill=LIME, edge=LIME)
    fig.text(0.052, 0.255, "INSIGHT", color="#121510", fontsize=10, fontweight="bold")
    fig.text(0.052, 0.20, f"Renewables reached {k['renewables']:.1f}%\nof electricity. {a.country} is at\nabout {k['renewables']/target:.0%} of its {target}%\n2030 target.",
             color="#121510", fontsize=15, fontweight="bold", va="center")

    # Heatmap
    panel(fig, 0.24, 0.04, 0.385, 0.245)
    ax = fig.add_axes([0.30, 0.06, 0.32, 0.17]); style(ax)
    fig.text(0.252, 0.255, "Renewables share by country and year (%)", color="white", fontsize=12, fontweight="bold")
    hm = (fact[fact.country.isin(PEERS) & fact.year.between(2015, 2024)]
          .pivot_table(index="country", columns="year", values="renewables_share_elec", aggfunc="mean")
          .reindex(PEERS))
    from matplotlib.colors import LinearSegmentedColormap
    ax.imshow(hm.values, aspect="auto", cmap=LinearSegmentedColormap.from_list("g", ["#2A3322", LIME]))
    ax.set_xticks(range(hm.shape[1]), hm.columns); ax.set_yticks(range(hm.shape[0]), hm.index)
    ax.tick_params(colors=TXT, labelsize=8)
    for (r, c), v in pd.DataFrame(hm).stack().items():
        ax.text(hm.columns.get_loc(c), hm.index.get_loc(r), f"{v:.0f}", ha="center", va="center", fontsize=7, color="#121510" if v > 15 else TXT)

    # Peers
    panel(fig, 0.64, 0.04, 0.32, 0.245)
    ax = fig.add_axes([0.70, 0.06, 0.25, 0.17]); style(ax)
    fig.text(0.652, 0.255, f"Egypt vs peers: renewables share (%) · {a.year}", color="white", fontsize=12, fontweight="bold")
    peers = (fact[(fact.year == a.year) & fact.country.isin(PEERS)].groupby("country").renewables_share_elec.mean()
             .sort_values())
    ax.barh(peers.index, peers.values, color=[LIME if c == a.country else "#4A5A33" for c in peers.index], height=0.6)
    ax.tick_params(colors=TXT, labelsize=9)
    for y, v in enumerate(peers.values): ax.text(v + 0.3, y, f"{v:.1f}%", va="center", color=TXT, fontsize=9)

    out = BASE / "green_metrics_dashboard.png"
    fig.savefig(out, dpi=100, facecolor=BG)
    print("saved", out)


if __name__ == "__main__":
    main()
