# Dashboards: Power BI + Tableau

**Project:** The 15-Minute Britain Index
**Deliverable:** Twin business-stakeholder dashboards designed in Power BI and Tableau, fed from the same analytical dataset that drives the Jupyter notebook and the interactive web app.

This document is the design specification. It includes the data model, page-by-page layouts, DAX measures (Power BI) and calculated fields (Tableau) needed, and a setup guide so the actual `.pbix` and `.twbx` files can be built in under an hour.

---

## Why two dashboards, not one

Geographic analysts in councils, the Department for Levelling Up, Housing and Communities (DLUHC), and Transport for the North run on Power BI. Academic and research teams in CDRC, urban observatories, and university partners often run on Tableau. A portfolio piece that demonstrates fluency in both is more useful than one that picks a side.

Both dashboards consume the same flat CSV (`outputs/gb_fmi_with_predictions.csv`, 42,539 rows × 25 columns). Both tell the same story: Britain is two countries (urban and rural), the urban/rural binary dominates accessibility variation, libraries are the weakest amenity, and the model fails to generalise to London.

They differ in interaction style and in what each tool does naturally well.

---

## Shared data model

Both tools point at the same source file: `outputs/gb_fmi_with_predictions.csv`.

```
area_code, region, country, urban_rural, lat, lng,
population, imd_score, imd_decile,
walk_gp, walk_school, walk_supermarket, walk_green_space, walk_pharmacy,
walk_post_office, walk_transit, walk_leisure, walk_library,
score_gp, score_school, ... (9 amenity scores),
fmi, amenities_within_15min, true_15min_neighbourhood, archetype
```

Optional second source: `outputs/spatial_cv.csv` (11 rows) for the model validation page.

No joins required. Both Power BI and Tableau read the CSV directly.

---

## Power BI dashboard

### Pages (4)

#### Page 1: National Overview
KPI cards across the top, regional choropleth on the left, amenity hierarchy bar chart on the right.

```
+------------------------------------------------+
| HEADLINE KPIs                                  |
| [42,539 areas] [60.4M people] [32.9% true 15m]  |
| [8.0M left behind]                              |
+------------------------------------------------+
| Region map of GB           | Amenity hierarchy  |
| (filled map, colour by FMI) | (clustered bars)   |
|                            |                    |
+------------------------------------------------+
| Top 5 / bottom 5 regions table                  |
+------------------------------------------------+
```

**Visuals:**
- 4 KPI Cards: total areas, total population, % in true 15-min, population in FMI<30
- Filled Map of GB regions, colour scale by mean FMI
- Clustered Column Chart of % within 15 min per amenity (green-amber-red conditional formatting)

**Slicers:** Region (multi-select), Urban/Rural (button group), Archetype (dropdown)

#### Page 2: Area Explorer
A drill-down page mimicking the web app's Area Lookup tab.

```
+------------------------------------------------+
| Slicer: Region | Slicer: Urban/Rural             |
+------------------------------------------------+
| Table: filtered areas with FMI, archetype       |
| (sortable, conditional formatting on FMI col)   |
+------------------------------------------------+
| Selected area drill-down:                       |
| Radar chart of 9 amenity scores                 |
| KPIs: pop, IMD, archetype                       |
+------------------------------------------------+
```

**Key visual:** A drilltrough page showing the 9-amenity radar for any selected area, plus its FMI percentile rank nationally.

#### Page 3: Equity Heatmap
The key insight page. A 2x10 heatmap of FMI by urban/rural × IMD decile.

**Visuals:**
- **Matrix visual** with conditional formatting (green-amber-red)
- Rows: Urban / Rural
- Columns: IMD decile 1-10
- Cell value: mean FMI

This single visual carries the project's main equity finding.

#### Page 4: Model Validation
The TRIPOD-honest page.

**Visuals:**
- **Bar chart** of spatial CV R-squared per region (red bar for London, green bars for others)
- **Scatter plot**: predicted FMI (x) vs actual FMI (y), with diagonal line and points colour-coded by region
- KPI cards: linear model R², RF CV R², mean spatial CV R², worst-fold R²
- Text panel explaining the London failure

### DAX measures

Place these on a new `_Measures` table.

```dax
Total Areas =
    DISTINCTCOUNT ( gb_fmi[area_code] )

Total Population =
    SUM ( gb_fmi[population] )

Mean FMI =
    AVERAGEX ( gb_fmi, gb_fmi[fmi] )

Pct True 15-Min =
    DIVIDE (
        CALCULATE ( SUM ( gb_fmi[population] ), gb_fmi[true_15min_neighbourhood] = 1 ),
        SUM ( gb_fmi[population] )
    )

Pct Left Behind =
    DIVIDE (
        CALCULATE ( SUM ( gb_fmi[population] ), gb_fmi[fmi] < 30 ),
        SUM ( gb_fmi[population] )
    )

Population Left Behind =
    CALCULATE ( SUM ( gb_fmi[population] ), gb_fmi[fmi] < 30 )

Pct Within 15 of GP =
    DIVIDE (
        CALCULATE ( SUM ( gb_fmi[population] ), gb_fmi[walk_gp] <= 15 ),
        SUM ( gb_fmi[population] )
    )
-- repeat for other 8 amenities
```

### Theme JSON

```json
{
  "name": "15-Minute Britain",
  "dataColors": ["#005EB8", "#D5722E", "#3D8B5A", "#C8333E", "#9A3412", "#C8843D", "#5C6471"],
  "background": "#FBFAF6",
  "foreground": "#1A1A2E",
  "tableAccent": "#D5722E"
}
```

---

## Tableau dashboard

### Sheet 1: Geographic choropleth + scatter
Two-pane sheet:
- **Left:** Filled-map of GB with regions or LSOAs, colour gradient on FMI, divergent palette centred on the GB mean (71)
- **Right:** Scatter of population density (x) vs FMI (y), bubble size = population, colour = country

### Sheet 2: Amenity hierarchy lollipop
Lollipop chart of % within 15 min per amenity, sorted descending. Green for top-tier (>80%), amber for mid (50-80%), red for bottom-tier (<50%).

### Sheet 3: Equity treemap
Treemap of population (size) by archetype × IMD decile, colour by FMI. Surfaces visually how the 8M "left behind" cluster by archetype.

### Dashboard

Combines all three sheets into one view, plus:
- Region multi-select filter
- Country radio button filter
- URL action: clicking on a region drills through to a region-specific Story

### Calculated fields

```
[FMI Tier] =
    IF [fmi] >= 80 THEN "True 15-min"
    ELSEIF [fmi] >= 50 THEN "Near 15-min"
    ELSEIF [fmi] >= 30 THEN "Partial access"
    ELSE "Left behind"
    END

[Population in Tier] =
    SUM([population])

[Mean Amenity Coverage] =
    AVG([amenities_within_15min])
```

### Story

A 4-slide Tableau Story walking the user through:
1. The headline: Britain is two countries
2. The amenity hierarchy: where to invest
3. The equity finding: geography beats deprivation
4. The methodological honesty: London breaks the model

---

## Setup steps (for both tools)

### Power BI

1. Open Power BI Desktop
2. Get Data → Text/CSV → `outputs/gb_fmi_with_predictions.csv`
3. Transform Data: set column types (numeric for FMI, walk_*, score_*; text for area_code, region, archetype)
4. Load
5. Create `_Measures` table with DAX above
6. Build the four pages per layouts above
7. Apply the JSON theme (View → Themes → Browse for themes)
8. Save as `FifteenMinute_Britain.pbix`

### Tableau

1. Open Tableau Desktop
2. Connect → Text File → `outputs/gb_fmi_with_predictions.csv`
3. Set dimensions and measures appropriately
4. Build sheets 1-3 per layouts above using calculated fields
5. Combine into one dashboard at 1280×800
6. Build a 4-slide story
7. Save as `FifteenMinute_Britain.twbx` (packaged workbook embedding data)

---

## Why this matters for the wider portfolio

The Python notebook + analysis script proves the analytical chops. The PowerPoint deck proves the communication chops. The interactive web app proves the engineering chops. The 3D immersive proves the visualisation chops. **The Power BI and Tableau dashboards prove the chops a working analytics team needs day-to-day**: turning a one-off analysis into a self-service tool a senior researcher or council planner can open on Monday morning, filter to their own region, and use without asking the analyst.

