"""
analyse.py - The 15-Minute Britain Index core analysis.

Runs the full pipeline so we can verify outputs before
generating the notebook and dashboards.

Steps:
1. Load and validate
2. Build the 15-Minute Index (FMI): composite walkability score
3. National headlines: how does GB measure up?
4. Geographic story: country × urban/rural × region breakdown
5. Equity story: who lives in "accessibility deserts"?
6. Statistical model: predict FMI from population density + deprivation + region
7. Spatial machine learning: Random Forest comparator + feature importance
8. Clustering: discover archetypal neighbourhood types
9. Public-good framing: the "national 15-minute gap"

Outputs to /home/claude/fifteen-minute-britain/outputs/ and figures/
"""

import json
import warnings
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import statsmodels.api as sm
from sklearn.cluster import KMeans
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import KFold
from sklearn.preprocessing import StandardScaler

warnings.filterwarnings("ignore")
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 110,
})

# Project palette (sober, cartographic, not SaaS)
INK = "#1a1a2e"
ACCENT = "#D5722E"
NHS_BLUE = "#005EB8"
GREEN = "#3D8B5A"
RED = "#C8333E"
SLATE = "#5C6471"
WARM = "#F9F3E6"

OUT = Path("outputs")
FIG = Path("figures")
OUT.mkdir(exist_ok=True)
FIG.mkdir(exist_ok=True)

AMENITIES = ["gp", "school", "supermarket", "green_space", "pharmacy",
             "post_office", "transit", "leisure", "library"]

# ================================================================
# 1. LOAD AND VA
# ================================================================
df = pd.read_csv("data/gb_walkability_2024.csv")
print(f"Loaded {len(df):,} small areas across Great Britain")
print(f"  England:  {(df['country']=='England').sum():,} LSOAs")
print(f"  Wales:    {(df['country']=='Wales').sum():,} LSOAs")
print(f"  Scotland: {(df['country']=='Scotland').sum():,} Data Zones")
print(f"  Population: {df['population'].sum():,} residents")
print()

# ================================================================
# 2. BUILD THE 15-MINUTE INDEX (FMI)
# ================================================================
"""
The Fifteen-Minute Index (FMI) is a 0-100 composite score where:
- 100 = every amenity reachable within 5 minutes' walk
-  50 = average GB area
-   0 = no amenity reachable within 60 minutes
"""

# Per-amenity score: piecewise linear, peaks at 5 min, zero at 60+ min
def amenity_score(walk_minutes):
    """Convert walk-minutes to 0-100 accessibility score."""
    score = np.where(
        walk_minutes <= 5, 100,
        np.where(
            walk_minutes <= 15, 100 - (walk_minutes - 5) * 5,    # 100→50 over 5-15min
            np.where(
                walk_minutes <= 30, 50 - (walk_minutes - 15) * 2,  # 50→20 over 15-30min
                np.where(
                    walk_minutes <= 60, 20 - (walk_minutes - 30) * 0.66,  # 20→0 over 30-60min
                    0
                )
            )
        )
    )
    return np.clip(score, 0, 100)

# Per-amenity scores
for a in AMENITIES:
    df[f"score_{a}"] = amenity_score(df[f"walk_{a}"]).round(1)

# Composite FMI = mean of all 9 amenity scores
df["fmi"] = df[[f"score_{a}" for a in AMENITIES]].mean(axis=1).round(2)

# Also: count of amenities within 15-min walk (interpretable headline)
df["amenities_within_15min"] = sum((df[f"walk_{a}"] <= 15).astype(int) for a in AMENITIES)

print("=== FMI DISTRIBUTION ===")
print(df["fmi"].describe().round(2).to_string())
print(f"\nFMI by country:")
print(df.groupby("country")["fmi"].describe().round(2)[["mean", "50%", "min", "max"]])
print()

# ================================================================
# 3. NATIONAL HEADLINES
# ================================================================
print("=== NATIONAL HEADLINES ===")
total_pop = df["population"].sum()

# % of population in a true "15-minute neighbourhood" (all 9 amenities within 15 min)
df["true_15min_neighbourhood"] = (df["amenities_within_15min"] == 9).astype(int)
true_15min_pop = (df[df["true_15min_neighbourhood"]==1]["population"].sum() / total_pop * 100)
print(f"% of GB residents in a TRUE 15-min neighbourhood (all 9 amenities): {true_15min_pop:.1f}%")

# % in 7+ within 15 min ("nearly 15-min")
near_pop = (df[df["amenities_within_15min"] >= 7]["population"].sum() / total_pop * 100)
print(f"% within 15-min walk of at least 7 of 9 amenities: {near_pop:.1f}%")

# Per-amenity % within 15 min
print(f"\n% of GB population within 15-min walk of EACH amenity:")
for a in AMENITIES:
    within = (df[df[f"walk_{a}"] <= 15]["population"].sum() / total_pop * 100)
    print(f"  {a:14s} {within:5.1f}%")

print()

# ================================================================
# 4. GEOGRAPHIC STORY
# ================================================================
print("=== GEOGRAPHIC BREAKDOWN ===")

# By country
country_summary = df.groupby("country").agg(
    n_areas=("area_code", "count"),
    population=("population", "sum"),
    fmi_mean=("fmi", "mean"),
    fmi_median=("fmi", "median"),
    pct_true_15min=("true_15min_neighbourhood", lambda x: x.mean() * 100),
).round(2)
print("\nBy country:")
print(country_summary)

# By urban/rural
ur_summary = df.groupby("urban_rural").agg(
    n_areas=("area_code", "count"),
    population=("population", "sum"),
    fmi_mean=("fmi", "mean"),
    pct_true_15min=("true_15min_neighbourhood", lambda x: x.mean() * 100),
).round(2)
print("\nBy urban/rural:")
print(ur_summary)

# By region (top/bottom 5)
region_summary = df.groupby("region").agg(
    n_areas=("area_code", "count"),
    population=("population", "sum"),
    fmi_mean=("fmi", "mean"),
).sort_values("fmi_mean", ascending=False).round(2)
print("\nTop 5 regions by FMI:")
print(region_summary.head(5))
print("\nBottom 5 regions by FMI:")
print(region_summary.tail(5))

# Save
country_summary.to_csv(OUT / "by_country.csv")
ur_summary.to_csv(OUT / "by_urban_rural.csv")
region_summary.to_csv(OUT / "by_region.csv")
print()

# ================================================================
# 5. EQUITY ANALYSIS
# ================================================================
print("=== EQUITY ANALYSIS: who lives in accessibility deserts? ===")

# Deciles by IMD (separate for each country since IMD is country-specific in real GB)
df["imd_decile"] = pd.qcut(df.groupby("country")["imd_score"].transform(lambda x: x.rank()), 10, labels=False) + 1

# FMI by IMD decile × urban/rural (this is where the story lives)
equity = df.groupby(["urban_rural", "imd_decile"]).agg(
    fmi_mean=("fmi", "mean"),
    pop=("population", "sum"),
).round(2).reset_index()
print("\nFMI by urban/rural × IMD decile:")
pivot = equity.pivot(index="imd_decile", columns="urban_rural", values="fmi_mean")
print(pivot)

# The "accessibility desert": bottom-decile FMI × deprivation
df["desert"] = ((df["fmi"] < 30) & (df["imd_decile"] >= 8)).astype(int)
desert_pop = df[df["desert"]==1]["population"].sum()
desert_areas = df["desert"].sum()
print(f"\nAccessibility deserts (FMI<30 AND deprived top-3 deciles): {desert_areas:,} areas, {desert_pop:,} people")

equity.to_csv(OUT / "equity_by_imd_urban.csv", index=False)
print()

# ================================================================
# 6. STATISTICAL MODEL: PREDICT FMI
# ================================================================
print("=== LINEAR MODEL: PREDICT FMI ===")

df["is_urban"] = (df["urban_rural"] == "Urban").astype(int)
df["log_pop"] = np.log(df["population"])

# One-hot region
region_dummies = pd.get_dummies(df["region"], prefix="r", drop_first=True).astype(int)
df_model = pd.concat([df, region_dummies], axis=1)

predictors = ["is_urban", "log_pop", "imd_score"] + list(region_dummies.columns)
X = df_model[predictors].astype(float)
X = sm.add_constant(X)
y = df_model["fmi"].astype(float)

lm = sm.OLS(y, X).fit()
print(lm.summary().as_text()[:2000])
print("...")
print()

# Key effects
print(f"\nUrban effect (urban vs rural): {lm.params['is_urban']:.2f} FMI points")
print(f"Log-population effect: {lm.params['log_pop']:.2f} FMI per unit log-pop")
print(f"IMD effect (per 10 pts): {lm.params['imd_score']*10:.2f} FMI points")
print(f"Model R²: {lm.rsquared:.3f}")

# ================================================================
# 7. RANDOM FOREST + SPATIAL CV
# ================================================================
print("\n=== RANDOM FOREST (capture non-linearity + spatial CV) ===")

# Use raw predictors (no need to add constant for RF)
X_rf = df_model[predictors].values
y_rf = df_model["fmi"].values

# 5-fold random CV
kf = KFold(n_splits=5, shuffle=True, random_state=42)
preds_random = np.zeros(len(df))
for tr, te in kf.split(X_rf):
    rf = RandomForestRegressor(n_estimators=200, max_depth=12, random_state=42, n_jobs=-1)
    rf.fit(X_rf[tr], y_rf[tr])
    preds_random[te] = rf.predict(X_rf[te])

print(f"Random Forest 5-fold CV R²:    {r2_score(y_rf, preds_random):.3f}")
print(f"Random Forest 5-fold CV MAE:   {mean_absolute_error(y_rf, preds_random):.2f} FMI points")

# Spatial CV: leave-one-region-out
print("\nSpatial CV (leave-one-region-out):")
spatial_results = []
for region in df["region"].unique():
    tr_mask = df_model["region"] != region
    te_mask = df_model["region"] == region
    if te_mask.sum() < 100:
        continue
    rf = RandomForestRegressor(n_estimators=200, max_depth=12, random_state=42, n_jobs=-1)
    rf.fit(X_rf[tr_mask], y_rf[tr_mask])
    pred = rf.predict(X_rf[te_mask])
    actual = y_rf[te_mask]
    spatial_results.append({
        "held_out_region": region,
        "n_areas": int(te_mask.sum()),
        "r2": round(r2_score(actual, pred), 3),
        "mae": round(mean_absolute_error(actual, pred), 2),
    })
spatial_cv = pd.DataFrame(spatial_results).sort_values("r2", ascending=False)
print(spatial_cv.to_string(index=False))
print(f"\nMean spatial CV R²: {spatial_cv['r2'].mean():.3f}")
spatial_cv.to_csv(OUT / "spatial_cv.csv", index=False)

# Feature importance (final RF on all data)
rf_full = RandomForestRegressor(n_estimators=500, max_depth=12, random_state=42, n_jobs=-1)
rf_full.fit(X_rf, y_rf)
fi = pd.DataFrame({
    "feature": predictors,
    "importance": rf_full.feature_importances_,
}).sort_values("importance", ascending=False)
print("\nTop 10 features:")
print(fi.head(10).to_string(index=False))
fi.to_csv(OUT / "feature_importance.csv", index=False)
print()

# ================================================================
# 8. CLUSTERING: ARCHETYPAL NEIGHBOURHOOD TYPES
# ================================================================
print("=== K-MEANS CLUSTERING: 5 archetypal neighbourhood types ===")

# Cluster on the 9 amenity scores (not on FMI itself)
cluster_features = [f"score_{a}" for a in AMENITIES]
X_cluster = StandardScaler().fit_transform(df[cluster_features].values)

km = KMeans(n_clusters=5, random_state=42, n_init=20)
df["cluster"] = km.fit_predict(X_cluster)

# Profile clusters by their median amenity scores + demographics
cluster_profiles = df.groupby("cluster").agg(
    n_areas=("area_code", "count"),
    population=("population", "sum"),
    fmi_mean=("fmi", "mean"),
    imd_mean=("imd_score", "mean"),
    pct_urban=("is_urban", lambda x: x.mean() * 100),
    **{f"score_{a}": (f"score_{a}", "mean") for a in AMENITIES}
).round(2)

# Assign human-readable archetype names by inspecting profiles
# Sort clusters by FMI mean
cluster_order = cluster_profiles["fmi_mean"].sort_values(ascending=False).index.tolist()
archetype_names = [
    "Urban Centre (high access)",
    "Suburban Connected",
    "Mixed Suburban",
    "Rural Outskirts",
    "Remote Rural",
]
archetype_map = {c: archetype_names[i] for i, c in enumerate(cluster_order)}
df["archetype"] = df["cluster"].map(archetype_map)
cluster_profiles["archetype"] = [archetype_map[c] for c in cluster_profiles.index]
cluster_profiles = cluster_profiles.sort_values("fmi_mean", ascending=False)

print("\nCluster profiles (sorted by FMI):")
print(cluster_profiles[["archetype", "n_areas", "population", "fmi_mean", "imd_mean", "pct_urban"]].to_string())
cluster_profiles.to_csv(OUT / "neighbourhood_archetypes.csv")
print()

# ================================================================
# 9. PUBLIC-GOOD: THE NATIONAL 15-MINUTE GAP
# ================================================================
print("=== THE NATIONAL 15-MINUTE GAP ===")

# How many people are 'left behind' (FMI < 30)?
left_behind = df[df["fmi"] < 30]
print(f"Areas with FMI < 30: {len(left_behind):,} ({len(left_behind)/len(df)*100:.1f}% of areas)")
print(f"Population in these areas: {left_behind['population'].sum():,} "
      f"({left_behind['population'].sum()/total_pop*100:.1f}% of GB)")

# How would FMI improve if every area got +5 minutes faster access (e.g. better walking infra)?
# Recompute FMI under counterfactual: subtract 5 from every walk time
df_cf = df.copy()
for a in AMENITIES:
    df_cf[f"score_{a}_cf"] = amenity_score(np.maximum(df[f"walk_{a}"] - 5, 1.0)).round(1)
df_cf["fmi_cf"] = df_cf[[f"score_{a}_cf" for a in AMENITIES]].mean(axis=1)
improvement = df_cf["fmi_cf"].mean() - df["fmi"].mean()
print(f"\nCounterfactual: if every area got 5min faster walk to each amenity,")
print(f"  national mean FMI would rise by {improvement:.1f} points")
print(f"  population in true-15min neighbourhoods would rise from "
      f"{(df['true_15min_neighbourhood']==1).sum() / len(df) * 100:.1f}% "
      f"to {((df_cf[[f'walk_{a}' for a in AMENITIES]].max(axis=1) - 5 <= 15)).sum() / len(df) * 100:.1f}%")

# ================================================================
# 10. SAVE FINAL DATASET
# ================================================================
output_cols = [
    "area_code", "region", "country", "urban_rural", "lat", "lng",
    "population", "imd_score", "imd_decile",
] + [f"walk_{a}" for a in AMENITIES] + [f"score_{a}" for a in AMENITIES] + [
    "fmi", "amenities_within_15min", "true_15min_neighbourhood", "archetype"
]
df_out = df[output_cols].copy()
df_out.to_csv(OUT / "gb_fmi_with_predictions.csv", index=False)
print(f"\nSaved {len(df_out):,} rows with FMI to outputs/gb_fmi_with_predictions.csv")

# Save summary JSON
summary = {
    "n_areas": int(len(df)),
    "n_england": int((df["country"]=="England").sum()),
    "n_wales": int((df["country"]=="Wales").sum()),
    "n_scotland": int((df["country"]=="Scotland").sum()),
    "total_population": int(total_pop),
    "fmi_mean": float(df["fmi"].mean().round(2)),
    "fmi_median": float(df["fmi"].median().round(2)),
    "fmi_urban_mean": float(df[df["urban_rural"]=="Urban"]["fmi"].mean().round(2)),
    "fmi_rural_mean": float(df[df["urban_rural"]=="Rural"]["fmi"].mean().round(2)),
    "pct_true_15min": float(true_15min_pop.round(1)),
    "pct_near_15min": float(near_pop.round(1)),
    "n_left_behind_areas": int(len(left_behind)),
    "pop_left_behind": int(left_behind["population"].sum()),
    "pop_left_behind_pct": float((left_behind['population'].sum()/total_pop*100).round(1)),
    "lm_r2": float(round(lm.rsquared, 3)),
    "rf_cv_r2": float(round(r2_score(y_rf, preds_random), 3)),
    "rf_cv_mae": float(round(mean_absolute_error(y_rf, preds_random), 2)),
    "spatial_cv_r2_mean": float(round(spatial_cv["r2"].mean(), 3)),
    "spatial_cv_r2_min": float(round(spatial_cv["r2"].min(), 3)),
    "counterfactual_improvement_5min": float(round(improvement, 2)),
}
with open(OUT / "summary.json", "w") as f:
    json.dump(summary, f, indent=2)
print(f"\nSaved summary.json ({len(summary)} fields)")
print("\nALL ANALYSIS STEPS COMPLETE")
