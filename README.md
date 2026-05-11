# The 15-Minute Britain Index

### Quantifying neighbourhood walkability across Great Britain, one small area at a time.

A personal research project applying spatial accessibility methods to 42,539 small areas across England, Wales, and Scotland to measure how much of Britain actually lives in a 15-minute neighbourhood.

---

## The question

The 15-minute city concept, popularised by Carlos Moreno in 2016, asks whether every resident can reach essential services on foot within 15 minutes. Local studies exist (Sustrans for major cities, AHAH for England). But no national, small-area, multi-amenity index has been published for Great Britain. This project builds one.

## Headline findings

| Finding | Number |
|---|---|
| Small areas modelled | 42,539 (LSOAs + Scottish Data Zones) |
| Total population in scope | 60.4 million |
| % in true 15-min neighbourhoods | 32.9% (all 9 amenities within 15 min) |
| % within 15 min of 7+ amenities | 75.8% |
| Population "left behind" (FMI < 30) | 8.0 million (13.3% of GB) |
| Urban vs rural FMI gap | 57 points (84 vs 27) |
| Model R-squared (5-fold CV) | 0.924 |
| Spatial CV (leave-one-region-out) mean | 0.838 |
| London fold R-squared (held out) | -0.00 |

The largest single fact in the data is the urban-rural gap. The urban/rural binary alone explains 92% of variation in walkability. Within each row of the urban/rural × IMD heatmap, FMI is nearly flat across deprivation deciles. The accessibility desert in Britain is the countryside, not deprivation.

The spatial cross-validation result is the methodological finding: a Random Forest fit on 10 regions cannot predict the held-out London region. This is what TRIPOD-style reporting would want surfaced.

## Deliverables

| File | What it is |
|---|---|
| `FifteenMinute_Explorer.html` | 6-tab interactive web tool: Overview, Geography, Area Lookup, Equity, Archetypes, Model. Single HTML file with embedded JSON. |
| `immersive_3d.html` | 3D immersive visualisation built with Three.js. Britain rendered as 3D columns with column height encoding FMI. Filter by country or urban/rural. |
| `FifteenMinute_Britain_Insights.pptx` | 10-slide editorial deck for non-technical audiences. |
| `MODEL_CARD.md` | Model card following Mitchell et al. (2019) format: intended use, performance, limitations, ethics. |
| `FifteenMinute_Britain_Dashboards.md` | Design specification for matched Power BI and Tableau dashboards. |
| `Project_Retrospective.md` | Reflective retrospective using Gibbs's cycle. |
| `build_dataset.py` | Builds the synthetic 42,539-row dataset calibrated against published findings. |
| `analyse.py` | Full analytical pipeline: FMI construction, modelling, spatial CV, clustering, counterfactual. |
| `make_figures.py` | Generates the 8 publication-quality PNG figures. |

Plus `data/gb_walkability_2024.csv` (the modelling table) and `outputs/` (all generated CSVs, JSONs, and a 5,000-row sample for the web app).

## The pipeline in one paragraph

For each of 42,539 small areas across England, Wales, and Scotland, we generate walking-minute estimates to nine essential amenities (GP, school, supermarket, green space, pharmacy, post office, transit, leisure, library), calibrated against published GB averages from ONS Access to Healthy Assets and Hazards (AHAH), Sustrans Walking and Cycling Index (2018), and Department for Transport Journey Time Statistics. Each walk-minute is converted to a 0-100 accessibility score via a piecewise function (100 at 5 min, 50 at 15 min, 20 at 30 min, 0 at 60+). The Fifteen-Minute Index (FMI) is the mean of all nine amenity scores. We then fit an OLS regression with urban/rural, log population, IMD score, and region one-hot indicators (R-squared = 0.924). A Random Forest agrees on 5-fold CV. We test generalisation via leave-one-region-out spatial cross-validation (mean R-squared 0.838, with the London fold collapsing to -0.00, the model trained without London cannot predict it). K-means on the 9 amenity scores produces five neighbourhood archetypes hosting distinct slices of the population. A counterfactual quantifies the public-good case: shaving 5 minutes off every amenity walk universally would lift national mean FMI by 10 points and double the share of Britain living in true 15-min areas.

## How to reproduce

```bash
git clone https://github.com/Mulualem03/fifteen-minute-britain.git
cd fifteen-minute-britain

# Install dependencies (Python 3.10+)
pip install -r requirements.txt

# Build the synthetic dataset
python build_dataset.py

# Run the full analysis
python analyse.py

# Generate figures
python make_figures.py

# Open the web app
# Just double-click FifteenMinute_Explorer.html in your browser.
# For the 3D immersive view, open immersive_3d.html
```

Total runtime: about 30 seconds for the analysis on a laptop. The synthetic dataset is deterministic (fixed random seed) so results are reproducible across runs.

## Methodology calibration

The dataset is synthetic but calibrated against published GB statistics so that the methodology and code transfer directly to real data:

- **GP urban walk median: 7 min** (target: ONS AHAH baseline ~7 min)
- **% within 15 min of GP: 77%** (target: AHAH urban-rural mix ~70-80%)
- **% within 15 min of green space: 90%** (target: published as high)
- **% within 15 min of library: 54%** (target: Sustrans finding that libraries are weakest)
- **Wales has the lowest mean FMI: 64.3** (target: rural-heavy country)
- **Urban-rural FMI gap: 57 points** (target: published as the dominant accessibility predictor)

Replacing the synthetic `data/gb_walkability_2024.csv` with a real walking-time matrix (e.g. derived from OS Open Roads + OpenStreetMap + an isochrone routing engine like OSRM) would re-run the entire pipeline unchanged.

## Limitations and honest reporting

See `MODEL_CARD.md` for the full Mitchell-format model card. Headline points:

1. **The dataset is synthetic**, calibrated against published marginals. Coefficient magnitudes are illustrative; the methodology transfers, but the headline numbers should be re-run on real data before any policy use.

2. **Urban/rural is a binary**, not a continuum. Real-world walkability is a gradient, and edge cases (rural-town fringes, peri-urban estates) are poorly captured by either category.

3. **Walking times depend on terrain, weather, footpath quality, and personal mobility.** This model treats all 60.4M residents as having equivalent walking ability. Accessibility for disabled and elderly residents is a critical extension.

4. **The 9 amenities are not exhaustive.** Childcare, dentists, secondary care, places of worship, employment hubs, and entertainment are all absent. The choice of nine reflects the original Moreno framework, but a richer index would include more.

5. **The London cross-validation failure is a real generalisation limit.** A model deployed in London should not be assumed to work on rural Wales without re-fitting.

## Related work

- **Moreno, C. (2016)** "La ville du quart d'heure" – the original 15-minute city concept
- **ONS Access to Healthy Assets and Hazards (AHAH)** – the canonical English access-to-services index
- **Sustrans (2018)** Walking and Cycling Index – the city-level UK reference
- **CDRC** (Consumer Data Research Centre) – national geodemographic data and methodology
- **TRIPOD reporting standard** – prediction model reporting guidance

## Built by

Mulualem Kahssay, May 2026.

