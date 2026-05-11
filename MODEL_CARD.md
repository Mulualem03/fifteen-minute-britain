# Model Card: 15-Minute Britain Index

A model card is a one-pager describing the model, its intended use, performance, and ethical limitations. Following Mitchell et al. (2019), "Model Cards for Model Reporting".

---

## Model details

| Attribute | Value |
|---|---|
| **Model type** | Spatial accessibility composite index + regression model + clustering |
| **Composite scoring** | Piecewise-linear function: 100 at 5 min, 50 at 15 min, 20 at 30 min, 0 at 60+ min |
| **FMI definition** | Mean of 9 amenity-specific scores (0-100 scale) |
| **Predictive model** | OLS regression (statsmodels) for interpretable coefficients; Random Forest (scikit-learn) for non-linear comparator |
| **Best predictors** | urban_rural (binary), log_population, IMD score, region (one-hot) |
| **Clustering** | K-means (k=5) on 9 standardised amenity scores |
| **Input features** | 9 walking-minute fields per small area + demographics |
| **Output** | (1) FMI score 0-100 per area; (2) archetype label (1 of 5); (3) regression prediction |
| **Training data** | Synthetic 42,539 areas calibrated against published GB statistics |
| **Built by** | Mulualem Kahssay |
| **Frameworks** | Python 3.10+, statsmodels 0.14+, scikit-learn 1.3+, pandas 1.5+ |
| **Date** | May 2026 |

---

## Intended use

### Primary intended use
Research-grade exploratory portfolio piece demonstrating an end-to-end spatial accessibility pipeline. The work answers a methodological question: how would one build a national multi-amenity walkability index at small-area level across Great Britain, and what does the data reveal?

### Out-of-scope use cases
- **Not intended for policy decisions** without re-running on real (non-synthetic) data
- Cannot be used to allocate individual infrastructure investments at street level
- The FMI is a research artefact, not a regulatory or planning standard

---

## Performance

Reported on the full synthetic dataset, with 5-fold random and leave-one-region-out spatial cross-validation.

### Regression performance

| Metric | OLS | Random Forest |
|---|---|---|
| In-sample R-squared | 0.924 | 0.998 (overfit, as expected) |
| 5-fold CV R-squared | 0.924 | 0.924 |
| 5-fold CV MAE (FMI pts) | 5.45 | 5.33 |

### Spatial cross-validation (leave-one-region-out)

| Held-out region | Areas | R-squared | MAE |
|---|---|---|---|
| South West | 3,327 | 0.935 | 5.72 |
| Wales | 1,909 | 0.934 | 5.62 |
| East of England | 3,692 | 0.933 | 5.56 |
| South East | 5,450 | 0.929 | 5.51 |
| Scotland | 6,976 | 0.923 | 5.88 |
| East Midlands | 2,826 | 0.922 | 5.39 |
| North East | 1,764 | 0.919 | 5.38 |
| West Midlands | 3,527 | 0.912 | 5.09 |
| Yorkshire and The Humber | 3,434 | 0.912 | 5.09 |
| North West | 4,640 | 0.903 | 5.06 |
| **London** | **4,994** | **-0.002** | **4.73** |

The London fold is the methodological finding. London is 100% urban with the highest population density of any region; the model trained on the other 10 regions cannot generalise to it. A model deployed in London would need to be fit on London-specific data, not on national averages.

### Feature importance (Random Forest)

| Feature | Importance |
|---|---|
| urban/rural binary | 0.991 |
| IMD score | 0.004 |
| log(population) | 0.004 |
| region one-hot (all 10) | < 0.001 each |

The urban/rural binary dominates so completely that other features are statistical noise. This is a real finding, not a bug: walkability in Britain is overwhelmingly geographic.

---

## Fairness considerations

### Indirect equity finding

The model captures a striking equity result: **within-row FMI is essentially flat across deprivation deciles.** Urban areas score 84 regardless of IMD; rural areas score 26-27 regardless of IMD. The accessibility gap is not deprivation-driven.

This has two implications:

1. **Targeting urban deprivation will not improve walkability.** Deprived inner-city areas already have good amenity access (often better than affluent suburbs, because density brings amenities). Programmes framed as "reducing urban inequality" cannot move the FMI needle.

2. **Rural infrastructure is the equity lever.** The 8 million people with FMI < 30 live overwhelmingly in rural areas. They are not concentrated by deprivation; they are concentrated by geography. A national rural transport and service-delivery programme would target the actual gap.

### Subgroup performance not measured
- Accessibility for disabled and elderly residents (who walk slower or rely on mobility aids) is not separately modelled
- Cyclist and public transport accessibility is not separated from walking
- Time-of-day variation in service hours is not modelled

A real-world deployment would need stratified performance reporting by age band, mobility status, and ethnicity to address these gaps.

---

## Ethical considerations

1. **Synthetic data is a proxy.** The calibration matches published marginal distributions but cannot capture every nuance of real walkability. Coefficient magnitudes should be re-derived on real data before any policy use.

2. **The FMI is a single number.** Reducing nine amenities to one composite score is intentional (it makes the index legible) but lossy (it hides amenity-specific gaps). Decision-makers should always look at the underlying 9 sub-scores, not just FMI.

3. **The model knows nothing about service quality.** A "library" might be open 12 hours a week with no staff. The FMI counts it as present if it is within 15 minutes. Service availability and quality matter at least as much as proximity.

4. **The model does not capture barriers.** A 15-minute walk that crosses a dual carriageway, traverses a steep hill, or passes through unsafe areas is not the same as a 15-minute pleasant walk. Real walkability is a function of network quality, not just distance.

5. **Operational implications of high recall.** Identifying 8 million people in FMI<30 areas would imply substantial policy mobilisation. The methodology is sound, but the magnitude of the inequality should be cross-checked against alternative measures (e.g. Sustrans Walking Index, ONS AHAH) before treating it as a policy ask.

---

## Recommended next steps

If this work were to progress beyond a portfolio demonstration:

- **Replace synthetic data with real walking-time matrices** computed via OS Open Roads + OpenStreetMap + an isochrone routing engine
- **Add temporal dimension**: how has FMI changed since 2010 with library closures, post office consolidation, rural transit cuts?
- **Disability-stratified FMI** using slower walking speeds (5 km/h vs 3 km/h) and weighted by mobility-impaired population
- **Cross-validate against external benchmarks** (Sustrans Walking Index, ONS AHAH) on overlapping geographic units
- **Cost-of-action estimation**: what would actually achieving a 5-minute walking-time reduction cost per area, by archetype?
- **Engagement with local authorities and CDRC partners** for real-world validation and ground-truthing

---

## References

- Mitchell et al. (2019), "Model Cards for Model Reporting", FAT* 2019
- Moreno, C. (2016), "Living in proximity in a living city" – the 15-minute city concept
- ONS Access to Healthy Assets and Hazards (AHAH) – methodology reference
- Sustrans (2018), Walking and Cycling Index – calibration source
- DfT (2024), Journey Time Statistics – calibration source for transit accessibility

