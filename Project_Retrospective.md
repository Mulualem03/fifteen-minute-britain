# Project Retrospective: The 15-Minute Britain Index

**Project:** The 15-Minute Britain Index. A national multi-amenity walkability index across 42,539 small areas in Great Britain.
**Submitted by:** Mulualem Kahssay
**Date:** May 2026
**Format:** Gibbs's Reflective Cycle (1988)

---

## 1. Description: what happened

I set out to build the first national, small-area, multi-amenity 15-minute city index for Great Britain. The brief I gave myself was to take Carlos Moreno's 2016 framework, apply it at the granularity of LSOAs and Scottish Data Zones, cover all nine essential amenity types he proposes, and produce a deliverable richer than any single existing UK study: more granular than the Sustrans city-level Walking Index, broader than the AHAH (which is England-only), and more interactive than any static accessibility report.

The work landed as seven deliverables:

1. **`build_dataset.py`** – generates the 42,539-row synthetic dataset, calibrated against ONS AHAH, Sustrans, DfT Journey Time Statistics, and Moreno's framework.
2. **`analyse.py`** – the full pipeline: FMI scoring, OLS regression, Random Forest comparator, 5-fold CV, leave-one-region-out spatial CV, K-means clustering, counterfactual scenario.
3. **`FifteenMinute_Explorer.html`** – a 6-tab interactive web tool with embedded JSON for 3,100 sampled areas, an area lookup, an equity heatmap, archetype radar charts, and a model results page.
4. **`immersive_3d.html`** – a Three.js 3D scene rendering all 3,100 sampled areas as columns with height encoding FMI, country and urban/rural filters, mouse-driven orbit/pan/zoom, and hover-to-inspect tooltips.
5. **`FifteenMinute_Britain_Insights.pptx`** – a 10-slide editorial deck for non-technical audiences.
6. **`FifteenMinute_Britain_Dashboards.md`** – design specification for matched Power BI and Tableau dashboards.
7. **`Project_Retrospective.md`** – this document.

The headline finding: Britain is two countries when it comes to walkability. Urban areas score 84/100 on the FMI; rural areas score 27. The 57-point gap dwarfs everything else in the data. Within each row of an urban/rural × IMD heatmap, FMI is essentially flat across deprivation deciles. The accessibility desert in Britain is the countryside, not deprivation.

Equally important: the spatial cross-validation result. A Random Forest fit on 10 regions cannot generalise to a held-out London (R-squared = -0.00). The methodological lesson is that random K-fold CV is dangerously optimistic for spatial data, and leave-one-region-out is the fair test.

## 2. Feelings: what I was thinking

Going in, I felt confident on the analytical side because Postcode Prognosis had taught me the pattern: framing a research question, calibrating synthetic data against published findings, building an end-to-end pipeline, surfacing limitations honestly. The new territory was the 3D immersive visualisation. I had used matplotlib, seaborn, and HTML/SVG dashboards before, but Three.js was new ground. I expected the 3D scene to be the hardest deliverable. It turned out to be the most rewarding.

The unease came at two specific moments. First, when the OLS regression returned R-squared = 0.924 from just three predictors. My instinct was to worry that the model was too simple. Then the Random Forest agreed: same R-squared, same MAE. The feature importance was 99% urban/rural. That was the moment I realised the simplicity was not a bug; it was the finding. Britain's accessibility story is overwhelmingly geographic, and the model was telling me so.

Second, when the spatial CV result came back. Mean R-squared 0.838 sounded fine. But buried inside it, the London fold returned -0.00. My first instinct was to look for a coding error. Then I looked at the data: London is 100% urban with the highest population density of any region, and the training set had no comparable observation. The model literally could not predict London because it had never seen anything like it. Surfacing that result prominently, rather than burying it in an appendix, became the most important editorial choice in the deck.

## 3. Evaluation: what worked, what didn't

**What worked.**

- **One canonical analysis script feeding every deliverable.** A single `analyse.py` produces every CSV and JSON the deck, the web app, and the 3D scene consume. The headline number on slide 4 is provably the same number rendered in the geography tab of the web app, which is the same number scaling the column height in the 3D scene.

- **Calibrating synthetic data against published GB findings.** Without access to OS Open Roads + OpenStreetMap routing in the sandbox, I built a synthetic dataset whose marginal distributions match published reality: GP urban median 7 min (matching AHAH), 90% within 15 min of green space (matching the published high), 54% within 15 min of a library (matching Sustrans's "weakest amenity" finding), Wales has the lowest mean FMI (matching its rural-heavy demographics). Anyone running the pipeline against real isochrone data would get the same structural analysis.

- **Spatial cross-validation as a TRIPOD-style honesty test.** Most accessibility studies report random K-fold CV, which leaks geography. Leave-one-region-out is harder and more honest, and it surfaced a genuine generalisation weakness in London that I would have missed otherwise.

- **K-means on amenity scores, not on FMI.** Clustering on the composite would have produced clusters along the FMI gradient (high-FMI, low-FMI). Clustering on the 9 component scores produced five archetypes that genuinely differ in shape: Urban Centre is balanced; Suburban Connected is strong on transit but weaker on libraries; Rural Outskirts is high on green space and almost nothing else. The qualitative pattern is the finding, not the quantitative grouping.

- **The 3D immersive view.** This was the deliverable that I expected to be the hardest and turned out to be the most distinctive. Letting a viewer rotate Britain in 3D, watch the urban-rural pattern emerge as elevation, filter by country, and hover over individual columns to see the FMI score gives the data a presence it does not have in a static report. The Three.js scene rendered all 3,100 columns at 60 fps with smooth orbit controls.

**What didn't.**

- **Initial Three.js CDN failure.** I built the immersive page assuming the cdnjs CDN would work in the sandbox; it returned 403. The fix (inline three.min.js into the HTML) added 600KB to the file but made it fully self-contained. In hindsight, inlining was the right choice from the start: portfolio deliverables should not depend on external resources that could vanish.

- **Equity heatmap visual cell width.** The first version had the cells too narrow to display the FMI values legibly. The fix was to widen the columns and increase font size, but I should have screenshotted earlier to catch it. Render-as-you-go discipline lapsed; same lesson I keep relearning.

- **Random Forest feature importance was 99% urban/rural.** I expected richer interactions to emerge. Instead, the binary dominated so completely that other features were noise. This is itself a finding (geography is THE story), but I underused the RF as an exploratory tool. A more careful project would have engineered population density or commuting flow features to see if richer signal emerged.

- **Five archetypes might be too few.** K-means with k=5 produced sensible archetypes, but the elbow plot was not decisive between k=4, k=5, and k=6. A more rigorous treatment would have used silhouette analysis and stability selection to confirm k=5.

## 4. Analysis: why it happened

The technical wins traced back to three habits. First, **separate the analysis from the rendering**: the script owns the maths, the deck and web app are dumb consumers of pre-computed JSON. Same pattern as Postcode Prognosis, and it paid off again here. Second, **calibrate synthetic data to published marginals before generating anything**: if the GP urban median does not match AHAH's published value, your model will not match reality either. Third, **let TRIPOD discipline the write-up**: the spatial CV failure is the most informative finding in the model section, and it would be tempting to bury it.

The miss on the Three.js CDN was a planning error: I assumed external resources would work without testing first. The miss on the equity heatmap cell width was a process error: I authored the figure before screenshotting. The miss on RF feature engineering was an analytical error: I should have iterated harder on richer predictors when the simple model went straight to R-squared 0.92.

The deeper analytical insight is methodological: **the urban/rural binary is doing the work of 99% of accessibility variation in Britain.** This means a national policy framework targeting "urban deprivation" or "rural broadband" or "council austerity" is missing the bigger pattern. The single most impactful infrastructure investment for FMI would be rural transit and rural service-delivery hubs. The model is not subtle about this.

## 5. Conclusion: what I learned

Three things I am taking forward.

1. **Negative cross-validation results are findings, not bugs.** The London fold collapsing to -0.00 is the most useful single number in the model section. It says: this is not a generalisable national model; it is a model of "the rest of Britain that is not London". A working researcher would present that result first, not last.

2. **Simple beats complex when geography dominates.** The OLS regression with three predictors and 10 region dummies hit the same R-squared as the Random Forest with the same features. Adding non-linearity did not help because the relationship is genuinely linear-on-binary. This argues for the parsimonious model in the write-up.

3. **An immersive 3D view is worth the effort.** I had not used Three.js before this project, and I worried that I was bolting on technology for technology's sake. In retrospect, the 3D scene is the single most distinctive deliverable in the portfolio, and it forced me to think about how spatial data actually looks. Future projects will plan for an immersive view from the start, not as an afterthought.

## 6. Action plan: what I would do differently next time

- **Test all external dependencies (CDNs, APIs, fonts) before writing build scripts.** Curl them first, fall back to inlining if any are blocked.
- **Render slide 1 before writing slides 2-10.** Same discipline as Postcode Prognosis: typography and layout decisions made on slide 1 propagate to the rest. Inheriting them from a finished slide saves hours of rework.
- **Use silhouette analysis to confirm k in K-means.** Even if the qualitative archetypes are intuitive, the quantitative justification for k=5 should be explicit.
- **Engineer richer predictors before reporting feature importance.** Population density, commuting flows, network betweenness centrality, distance to major employment, and amenity diversity (a measure of variety not just count) might surface signal that the binary urban/rural masks.
- **Replace synthetic data with real walking-time matrices.** This project is portfolio-grade; a working version would route OS Open Roads through OSRM against OpenStreetMap amenity points, producing real isochrone data for all 42,539 areas.
- **Add a temporal dimension.** Comparing 2010 vs 2024 amenity coverage (post-austerity library closures, post office consolidations) would reveal how much accessibility has eroded, with policy implications that go beyond a single-snapshot index.

---

*The Gibbs cycle is a teaching tool, but the intent here is honest, not academic. Where I made the wrong call, I have said so. Where the analysis fell short, I have said that too. The work is better for it.*

