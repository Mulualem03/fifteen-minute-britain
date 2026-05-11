"""
make_figures.py - generate the 8 key figures for the deliverables.
"""
import json
import warnings
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

warnings.filterwarnings("ignore")

# Palette (cartographic / sober)
INK = "#1a1a2e"
ACCENT = "#D5722E"
RUST = "#9A3412"
NHS_BLUE = "#005EB8"
GREEN = "#3D8B5A"
RED = "#C8333E"
SLATE = "#5C6471"
WARM = "#F9F3E6"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 130,
    "axes.titleweight": "bold",
    "axes.titlepad": 12,
})

AMENITIES = ["gp", "school", "supermarket", "green_space", "pharmacy",
             "post_office", "transit", "leisure", "library"]
AMENITY_LABELS = ["GP", "School", "Supermarket", "Green Space", "Pharmacy",
                  "Post Office", "Transit", "Leisure", "Library"]

FIG = Path("figures")
FIG.mkdir(exist_ok=True)

df = pd.read_csv("outputs/gb_fmi_with_predictions.csv")
summary = json.load(open("outputs/summary.json"))

# ============================================================
# FIGURE 1: National headline grid (4 stat cards as one image)
# ============================================================
fig, axes = plt.subplots(1, 4, figsize=(14, 3))
stats = [
    {"value": "42,539", "label": "small areas modelled", "sub": "across Great Britain", "color": NHS_BLUE},
    {"value": "60.4M", "label": "residents in scope", "sub": "England + Wales + Scotland", "color": INK},
    {"value": "32.9%", "label": "live in TRUE 15-min areas", "sub": "all 9 amenities within 15 min walk", "color": ACCENT},
    {"value": "8.0M", "label": "left behind (FMI < 30)", "sub": "13.3% of GB, mostly rural", "color": RUST},
]
for ax, st in zip(axes, stats):
    ax.text(0.5, 0.60, st["value"], ha="center", va="center",
            fontsize=44, fontweight="bold", color=st["color"], transform=ax.transAxes)
    ax.text(0.5, 0.28, st["label"], ha="center", va="center",
            fontsize=11, color=INK, transform=ax.transAxes)
    ax.text(0.5, 0.12, st["sub"], ha="center", va="center",
            fontsize=9, color=SLATE, style="italic", transform=ax.transAxes)
    ax.set_xticks([]); ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)
plt.suptitle("The 15-Minute Britain Index, headline numbers",
             fontsize=14, fontweight="bold", y=1.05)
plt.tight_layout()
plt.savefig(FIG / "fig_01_headlines.png", dpi=150, bbox_inches="tight", facecolor="white")
plt.close()
print("Saved fig_01_headlines.png")

# ============================================================
# FIGURE 2: FMI distribution + urban/rural split
# ============================================================
fig, ax = plt.subplots(1, 2, figsize=(13, 5))

# Left: histogram of FMI, separated by urban/rural
urban = df[df["urban_rural"] == "Urban"]["fmi"]
rural = df[df["urban_rural"] == "Rural"]["fmi"]
ax[0].hist(urban, bins=50, alpha=0.65, color=NHS_BLUE, label=f"Urban (n={len(urban):,})",
           edgecolor="white", linewidth=0.5)
ax[0].hist(rural, bins=50, alpha=0.65, color=ACCENT, label=f"Rural (n={len(rural):,})",
           edgecolor="white", linewidth=0.5)
ax[0].axvline(df["fmi"].mean(), color=INK, linewidth=1.5, linestyle="--",
              label=f"GB mean: {df['fmi'].mean():.0f}")
ax[0].set_xlabel("Fifteen-Minute Index (0-100)")
ax[0].set_ylabel("Number of areas")
ax[0].set_title("FMI distribution: bimodal urban-rural split", fontsize=12)
ax[0].legend(loc="upper left", fontsize=10, frameon=False)
ax[0].grid(True, alpha=0.3, axis="y")

# Right: per-amenity % within 15 min (national)
pct_within = []
for a in AMENITIES:
    pct = (df[df[f"walk_{a}"] <= 15]["population"].sum() / df["population"].sum() * 100)
    pct_within.append(pct)

sorted_data = sorted(zip(AMENITY_LABELS, pct_within), key=lambda x: -x[1])
sorted_labels, sorted_pcts = zip(*sorted_data)
colors = plt.cm.RdYlGn(np.linspace(0.25, 0.85, len(AMENITIES)))
ax[1].barh(range(len(sorted_labels)), sorted_pcts, color=colors,
           edgecolor="white", linewidth=1)
ax[1].set_yticks(range(len(sorted_labels)))
ax[1].set_yticklabels(sorted_labels)
ax[1].set_xlabel("% of GB population within 15-min walk")
ax[1].set_title("Access varies enormously by amenity type", fontsize=12)
ax[1].invert_yaxis()
for i, v in enumerate(sorted_pcts):
    ax[1].text(v + 1, i, f"{v:.0f}%", va="center", fontsize=10, color=INK)
ax[1].set_xlim(0, 105)
ax[1].grid(True, alpha=0.3, axis="x")

plt.tight_layout()
plt.savefig(FIG / "fig_02_distribution_amenities.png", dpi=150, bbox_inches="tight", facecolor="white")
plt.close()
print("Saved fig_02_distribution_amenities.png")

# ============================================================
# FIGURE 3: Country comparison
# ============================================================
fig, ax = plt.subplots(figsize=(11, 5))

country_data = df.groupby("country").agg(
    fmi=("fmi", "mean"),
    pop=("population", "sum"),
    pct_true=("true_15min_neighbourhood", lambda x: x.mean() * 100),
).round(2).sort_values("fmi", ascending=False)

x = np.arange(len(country_data))
width = 0.35
bars1 = ax.bar(x - width/2, country_data["fmi"], width, color=NHS_BLUE,
               edgecolor="white", linewidth=1, label="Mean FMI (0-100)")
bars2 = ax.bar(x + width/2, country_data["pct_true"], width, color=ACCENT,
               edgecolor="white", linewidth=1, label="% in true 15-min areas")

ax.set_xticks(x)
ax.set_xticklabels(country_data.index)
ax.set_ylabel("Score / Percentage")
ax.set_title("Britain's three countries: nearly identical accessibility headlines", fontsize=12)
ax.legend(frameon=False, fontsize=10)
ax.grid(True, alpha=0.3, axis="y")

for bar in bars1:
    h = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2, h + 1, f"{h:.0f}",
            ha="center", fontsize=10, color=INK)
for bar in bars2:
    h = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2, h + 1, f"{h:.0f}%",
            ha="center", fontsize=10, color=INK)

plt.tight_layout()
plt.savefig(FIG / "fig_03_country_comparison.png", dpi=150, bbox_inches="tight", facecolor="white")
plt.close()
print("Saved fig_03_country_comparison.png")

# ============================================================
# FIGURE 4: Region ranking
# ============================================================
fig, ax = plt.subplots(figsize=(10, 6))

region_data = df.groupby("region").agg(
    fmi=("fmi", "mean"),
    pop=("population", "sum"),
).round(2).sort_values("fmi", ascending=True)

colors_r = plt.cm.RdYlGn(np.linspace(0.2, 0.85, len(region_data)))
ax.barh(range(len(region_data)), region_data["fmi"], color=colors_r,
        edgecolor="white", linewidth=1)
ax.set_yticks(range(len(region_data)))
ax.set_yticklabels(region_data.index, fontsize=10)
ax.set_xlabel("Mean Fifteen-Minute Index")
ax.set_title("London leads, the South West trails: regional FMI ranking", fontsize=12)
ax.axvline(df["fmi"].mean(), color=INK, linewidth=1.5, linestyle="--",
           label=f"GB mean: {df['fmi'].mean():.1f}")
ax.legend(frameon=False, loc="lower right", fontsize=10)
ax.grid(True, alpha=0.3, axis="x")

for i, v in enumerate(region_data["fmi"]):
    ax.text(v + 1, i, f"{v:.1f}", va="center", fontsize=9, color=INK)

plt.tight_layout()
plt.savefig(FIG / "fig_04_region_ranking.png", dpi=150, bbox_inches="tight", facecolor="white")
plt.close()
print("Saved fig_04_region_ranking.png")

# ============================================================
# FIGURE 5: Equity heatmap (urban/rural × IMD decile)
# ============================================================
fig, ax = plt.subplots(figsize=(11, 5))

equity = df.pivot_table(
    values="fmi", index="urban_rural", columns="imd_decile", aggfunc="mean"
).round(1)
# Reorder rows
equity = equity.loc[["Urban", "Rural"]]

sns.heatmap(equity, annot=True, fmt=".0f", cmap="RdYlGn",
            cbar_kws={"label": "Mean FMI"}, ax=ax,
            vmin=15, vmax=90, linewidths=1, linecolor="white",
            annot_kws={"fontsize": 11, "fontweight": "bold"})
ax.set_xlabel("IMD decile (1 = most affluent, 10 = most deprived)")
ax.set_ylabel("")
ax.set_title("FMI by urban/rural × deprivation: geography dominates inequality", fontsize=12)

plt.tight_layout()
plt.savefig(FIG / "fig_05_equity_heatmap.png", dpi=150, bbox_inches="tight", facecolor="white")
plt.close()
print("Saved fig_05_equity_heatmap.png")

# ============================================================
# FIGURE 6: 5 archetypal neighbourhood types (radar/spider chart)
# ============================================================
fig = plt.figure(figsize=(14, 8))
archetypes_order = df.groupby("archetype")["fmi"].mean().sort_values(ascending=False).index.tolist()

amenity_score_cols = [f"score_{a}" for a in AMENITIES]
N = len(AMENITIES)
angles = [n / N * 2 * np.pi for n in range(N)]
angles += angles[:1]  # close the loop

archetype_colors = {
    "Urban Centre (high access)": NHS_BLUE,
    "Suburban Connected": GREEN,
    "Mixed Suburban": ACCENT,
    "Rural Outskirts": "#C8843D",
    "Remote Rural": RUST,
}

for idx, archetype in enumerate(archetypes_order):
    ax = fig.add_subplot(2, 3, idx + 1, projection="polar")
    profile = df[df["archetype"] == archetype][amenity_score_cols].mean().values
    profile = np.concatenate([profile, [profile[0]]])  # close loop
    color = archetype_colors.get(archetype, SLATE)

    ax.plot(angles, profile, color=color, linewidth=2)
    ax.fill(angles, profile, color=color, alpha=0.25)
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(AMENITY_LABELS, fontsize=8)
    ax.set_ylim(0, 100)
    ax.set_yticks([25, 50, 75])
    ax.set_yticklabels(["25", "50", "75"], fontsize=7, color=SLATE)
    ax.set_title(archetype, fontsize=11, fontweight="bold", pad=18, color=color)

    n = (df["archetype"] == archetype).sum()
    pop = df[df["archetype"] == archetype]["population"].sum()
    ax.text(0, -0.18, f"{n:,} areas · {pop/1e6:.1f}M people",
            ha="center", transform=ax.transAxes, fontsize=9, color=SLATE)

# Add summary subplot
ax_summary = fig.add_subplot(2, 3, 6)
ax_summary.axis("off")
ax_summary.text(0.5, 0.92, "Five archetypal\nneighbourhood types", ha="center", va="top",
                transform=ax_summary.transAxes, fontsize=14, fontweight="bold")
ax_summary.text(0.5, 0.65, "Discovered via K-means clustering\non the 9 amenity scores.",
                ha="center", va="top", transform=ax_summary.transAxes,
                fontsize=10, color=SLATE, style="italic")
ax_summary.text(0.5, 0.40,
                "Urban Centre and Suburban\ntogether host 47.3M people\n(78% of GB).\n\n"
                "Rural Outskirts and Remote Rural\nhost 13.1M people, on average\n50+ FMI points lower.",
                ha="center", va="top", transform=ax_summary.transAxes, fontsize=10)

plt.suptitle("Each archetype tells a different story about access",
             fontsize=14, fontweight="bold", y=1.0)
plt.tight_layout()
plt.savefig(FIG / "fig_06_archetypes_radar.png", dpi=150, bbox_inches="tight", facecolor="white")
plt.close()
print("Saved fig_06_archetypes_radar.png")

# ============================================================
# FIGURE 7: Geographic scatter (mini-map)
# ============================================================
fig, ax = plt.subplots(figsize=(9, 11))

# Sample 5000 for plotting speed
sample = df.sample(5000, random_state=42)
sc = ax.scatter(sample["lng"], sample["lat"], c=sample["fmi"],
                cmap="RdYlGn", s=5, alpha=0.6, edgecolors="none",
                vmin=0, vmax=100)
cb = plt.colorbar(sc, ax=ax, label="Fifteen-Minute Index", shrink=0.6)
cb.outline.set_visible(False)

ax.set_xlabel("Longitude")
ax.set_ylabel("Latitude")
ax.set_title("Britain's 15-minute geography\n(5,000 areas sampled, colour = FMI)",
             fontsize=12)
ax.set_aspect("equal")
ax.grid(True, alpha=0.3)

# Annotate major cities
city_annotations = [
    ("London", -0.13, 51.50),
    ("Manchester", -2.24, 53.48),
    ("Edinburgh", -3.19, 55.95),
    ("Cardiff", -3.18, 51.48),
    ("Newcastle", -1.6, 54.97),
]
for name, lng, lat in city_annotations:
    ax.annotate(name, (lng, lat), fontsize=9, fontweight="bold",
                color=INK, xytext=(5, 5), textcoords="offset points",
                bbox=dict(boxstyle="round,pad=0.3", facecolor="white", edgecolor="none", alpha=0.7))

plt.tight_layout()
plt.savefig(FIG / "fig_07_geography_map.png", dpi=150, bbox_inches="tight", facecolor="white")
plt.close()
print("Saved fig_07_geography_map.png")

# ============================================================
# FIGURE 8: Counterfactual + spatial CV
# ============================================================
fig, ax = plt.subplots(1, 2, figsize=(14, 5))

# Left: counterfactual
walk_reductions = [0, 1, 2, 3, 4, 5, 7, 10]
fmi_means = []

def amenity_score(walk_minutes):
    score = np.where(
        walk_minutes <= 5, 100,
        np.where(
            walk_minutes <= 15, 100 - (walk_minutes - 5) * 5,
            np.where(
                walk_minutes <= 30, 50 - (walk_minutes - 15) * 2,
                np.where(
                    walk_minutes <= 60, 20 - (walk_minutes - 30) * 0.66,
                    0
                )
            )
        )
    )
    return np.clip(score, 0, 100)

for reduction in walk_reductions:
    scores = []
    for a in AMENITIES:
        s = amenity_score(np.maximum(df[f"walk_{a}"] - reduction, 1.0))
        scores.append(s)
    fmi_cf = np.mean(scores, axis=0).mean()
    fmi_means.append(fmi_cf)

ax[0].plot(walk_reductions, fmi_means, marker="o", linewidth=2.5,
           color=ACCENT, markersize=9, markerfacecolor="white",
           markeredgecolor=ACCENT, markeredgewidth=2)
ax[0].fill_between(walk_reductions, fmi_means, alpha=0.15, color=ACCENT)
ax[0].set_xlabel("Minutes shaved off every amenity walk")
ax[0].set_ylabel("National mean FMI")
ax[0].set_title("Walking infrastructure investment compounds", fontsize=12)
ax[0].grid(True, alpha=0.3)
for x, y in zip(walk_reductions, fmi_means):
    ax[0].text(x, y + 1, f"{y:.1f}", ha="center", fontsize=9, color=INK)

# Right: spatial CV results
spatial_cv = pd.read_csv("outputs/spatial_cv.csv").sort_values("r2", ascending=True)
colors_cv = ["#C8333E" if r < 0.3 else "#D5722E" if r < 0.7 else "#3D8B5A" for r in spatial_cv["r2"]]
ax[1].barh(range(len(spatial_cv)), spatial_cv["r2"], color=colors_cv,
           edgecolor="white", linewidth=1)
ax[1].set_yticks(range(len(spatial_cv)))
ax[1].set_yticklabels(spatial_cv["held_out_region"], fontsize=10)
ax[1].set_xlabel("Spatial CV R² (leave-one-region-out)")
ax[1].set_title("London is the outlier: model fails to transfer", fontsize=12)
ax[1].axvline(0, color=INK, linewidth=1)
ax[1].axvline(spatial_cv["r2"].mean(), color=INK, linewidth=1, linestyle="--",
              label=f"Mean: {spatial_cv['r2'].mean():.2f}")
ax[1].legend(frameon=False, loc="lower right", fontsize=10)
ax[1].grid(True, alpha=0.3, axis="x")

for i, v in enumerate(spatial_cv["r2"]):
    ax[1].text(v + 0.02 if v > 0 else v - 0.02, i, f"{v:+.2f}",
               va="center", fontsize=9, color=INK,
               ha="left" if v > 0 else "right")

plt.tight_layout()
plt.savefig(FIG / "fig_08_counterfactual_cv.png", dpi=150, bbox_inches="tight", facecolor="white")
plt.close()
print("Saved fig_08_counterfactual_cv.png")

print(f"\nTotal figures: {len(list(FIG.glob('*.png')))}")
