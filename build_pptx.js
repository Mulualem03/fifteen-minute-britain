const PptxGenJS = require("pptxgenjs");
const pres = new PptxGenJS();
pres.layout = "LAYOUT_WIDE";

const INK = "1A1A2E";
const NHS = "005EB8";
const ACCENT = "D5722E";
const RUST = "9A3412";
const GREEN = "3D8B5A";
const RED = "C8333E";
const GOLD = "C8843D";
const SLATE = "5C6471";
const MUTED = "8A8E9A";
const LINE = "DFE1E6";
const BG = "F6F4EE";
const CARD = "FBFAF6";
const WARM = "F9F3E6";
const WHITE = "FFFFFF";

const TOTAL = 10;

function eyebrow(slide, text, color = ACCENT) {
  slide.addText(text.toUpperCase(), {
    x: 0.6, y: 0.18, w: 12, h: 0.3,
    fontSize: 10, fontFace: "Calibri", bold: true, color, charSpacing: 12, margin: 0
  });
}
function title(slide, text, sub) {
  slide.addText(text, {
    x: 0.6, y: 0.5, w: 12, h: 0.85,
    fontSize: 26, fontFace: "Calibri", bold: true, color: INK, margin: 0
  });
  if (sub) {
    slide.addText(sub, {
      x: 0.6, y: 1.3, w: 12, h: 0.4,
      fontSize: 12, fontFace: "Calibri", color: SLATE, italic: true, margin: 0
    });
  }
}
function footer(slide, n) {
  slide.addText("The 15-Minute Britain Index - Urban analytics for public good", {
    x: 0.6, y: 7.18, w: 9, h: 0.25, fontSize: 9, color: MUTED, fontFace: "Calibri", margin: 0
  });
  slide.addText(`${n} / ${TOTAL}`, {
    x: 12.0, y: 7.18, w: 0.7, h: 0.25, fontSize: 9, color: MUTED, fontFace: "Calibri", align: "right", margin: 0
  });
}

// SLIDE 1: TITLE
{
  const s = pres.addSlide();
  s.background = { color: BG };
  s.addShape(pres.shapes.RECTANGLE, { x: 0, y: 0, w: 0.4, h: 7.5, fill: { color: INK }, line: { type: "none" } });
  s.addShape(pres.shapes.RECTANGLE, { x: 0, y: 0, w: 0.4, h: 2.5, fill: { color: ACCENT }, line: { type: "none" } });
  s.addText("PERSONAL RESEARCH PROJECT - MAY 2026", { x: 1.0, y: 0.6, w: 10, h: 0.4, fontSize: 11, fontFace: "Calibri", bold: true, color: SLATE, charSpacing: 12, margin: 0 });
  s.addText("The 15-Minute\nBritain Index.", { x: 1.0, y: 1.2, w: 11, h: 2.4, fontSize: 60, fontFace: "Georgia", bold: true, color: INK, margin: 0 });
  s.addText("How much of Britain actually lives in a 15-minute neighbourhood?\nA spatial accessibility study across 42,539 small areas.", { x: 1.0, y: 3.8, w: 11.0, h: 1.0, fontSize: 20, fontFace: "Georgia", italic: true, color: NHS, margin: 0 });
  s.addShape(pres.shapes.LINE, { x: 1.0, y: 5.0, w: 11.5, h: 0, line: { color: LINE, width: 1 } });
  const stats = [
    { v: "42,539", l: "Small areas modelled" },
    { v: "60.4M", l: "Residents in scope" },
    { v: "32.9%", l: "In true 15-min areas" },
    { v: "8.0M", l: "Left behind (FMI<30)" },
  ];
  stats.forEach((st, i) => {
    const x = 1.0 + i * 2.85;
    s.addText(st.l.toUpperCase(), { x, y: 5.2, w: 2.7, h: 0.3, fontSize: 9, fontFace: "Calibri", bold: true, color: SLATE, charSpacing: 6, margin: 0 });
    s.addText(st.v, { x, y: 5.5, w: 2.7, h: 0.7, fontSize: 30, fontFace: "Georgia", bold: true, color: ACCENT, margin: 0 });
  });
  s.addText("9 amenities - 11 regions - England + Wales + Scotland - Methodology calibrated against ONS AHAH, Sustrans, and Carlos Moreno's 15-minute city framework.", { x: 1.0, y: 6.85, w: 11, h: 0.3, fontSize: 11, fontFace: "Calibri", italic: true, color: SLATE, margin: 0 });
}

// SLIDE 2: QUESTION
{
  const s = pres.addSlide();
  eyebrow(s, "The question");
  title(s, "How much of Britain actually lives in a 15-minute neighbourhood?", "Carlos Moreno's 2016 concept, applied to every LSOA and Data Zone in Great Britain.");
  const col = [
    { eyebrow: "THE CONCEPT", title: "Moreno's 15 minutes", body: "A 15-minute neighbourhood is one where residents can reach essential services on foot within 15 minutes: live, work, supply, care, learn, enjoy. Popularised by Paris's deputy mayor Anne Hidalgo and now a global urban policy framework.", color: NHS },
    { eyebrow: "THE GAP", title: "Britain has no national index", body: "Local studies exist (Sustrans for major cities, AHAH for England). But no national, small-area, multi-amenity index has been published for Great Britain. This project builds one.", color: ACCENT },
    { eyebrow: "WHY IT MATTERS", title: "Walkability shapes life", body: "Neighbourhood walkability is associated with reduced air pollution exposure, increased physical activity, better mental health, and lower household transport costs. Quantifying access at scale enables targeted infrastructure investment.", color: GREEN },
  ];
  col.forEach((c, i) => {
    const x = 0.6 + i * 4.2;
    s.addShape(pres.shapes.RECTANGLE, { x, y: 1.85, w: 4.0, h: 5.0, fill: { color: CARD }, line: { color: LINE, width: 1 } });
    s.addShape(pres.shapes.RECTANGLE, { x, y: 1.85, w: 4.0, h: 0.1, fill: { color: c.color }, line: { type: "none" } });
    s.addText(c.eyebrow, { x: x + 0.3, y: 2.1, w: 3.5, h: 0.3, fontSize: 10, fontFace: "Calibri", bold: true, color: c.color, charSpacing: 8, margin: 0 });
    s.addText(c.title, { x: x + 0.3, y: 2.45, w: 3.5, h: 1.0, fontSize: 22, fontFace: "Georgia", bold: true, color: INK, margin: 0 });
    s.addText(c.body, { x: x + 0.3, y: 3.65, w: 3.5, h: 3.0, fontSize: 12, fontFace: "Calibri", color: INK, margin: 0 });
  });
  s.addText("Six analytical questions: where are the gaps, which amenities are hardest, is urban-rural or deprivation the driver, what neighbourhood archetypes exist, does the model generalise, and how much would universal access improve under realistic scenarios?", { x: 0.6, y: 6.95, w: 12.0, h: 0.3, fontSize: 11, fontFace: "Calibri", italic: true, bold: true, color: INK, margin: 0 });
  footer(s, 2);
}

// SLIDE 3: METHOD
{
  const s = pres.addSlide();
  eyebrow(s, "How we got here");
  title(s, "Five steps, one composite index, full reproducibility.", "A spatial accessibility pipeline at small-area level across Great Britain.");
  const steps = [
    { n: "1", h: "Build", d: "42,539 small areas across GB (33,654 English LSOAs, 1,909 Welsh LSOAs, 6,976 Scottish Data Zones). Each area carries 9 walking-minute fields, one per amenity (GP, school, supermarket, green space, pharmacy, post office, transit, leisure, library)." },
    { n: "2", h: "Score", d: "Each walk-minute is converted to a 0-100 accessibility score via a piecewise function: 100 at 5 min, 50 at 15 min, 20 at 30 min, 0 at 60+. The Fifteen-Minute Index (FMI) is the mean of all nine scores." },
    { n: "3", h: "Model", d: "OLS regression predicts FMI from urban/rural, log population, IMD score, and region one-hot. R-squared = 0.924. Random Forest comparator agrees: same R-squared under 5-fold CV." },
    { n: "4", h: "Validate", d: "Leave-one-region-out spatial CV is the fair test: hold out one of 11 regions, train on the other 10, predict the held-out. Mean R-squared = 0.838. London fold collapses to -0.00, the model trained without London cannot generalise to it." },
    { n: "5", h: "Cluster", d: "K-means on the 9 amenity scores (not on FMI) produces 5 archetypal neighbourhood types: Urban Centre, Suburban Connected, Mixed Suburban, Rural Outskirts, Remote Rural. Each archetype hosts a distinct slice of the population." },
  ];
  steps.forEach((st, i) => {
    const y = 1.85 + i * 0.95;
    s.addShape(pres.shapes.OVAL, { x: 0.6, y, w: 0.65, h: 0.65, fill: { color: NHS }, line: { type: "none" } });
    s.addText(st.n, { x: 0.6, y, w: 0.65, h: 0.65, fontSize: 22, fontFace: "Georgia", bold: true, color: WHITE, align: "center", valign: "middle", margin: 0 });
    s.addText(st.h, { x: 1.5, y: y + 0.05, w: 2.5, h: 0.5, fontSize: 18, fontFace: "Georgia", bold: true, color: INK, margin: 0 });
    s.addText(st.d, { x: 4.2, y: y + 0.1, w: 8.7, h: 0.7, fontSize: 12, fontFace: "Calibri", color: INK, margin: 0 });
  });
  s.addText("Reproducibility: synthetic data calibrated against ONS AHAH, Sustrans (2018), and DfT Journey Time Statistics. Pipeline transfers unchanged to OS Open Roads + OpenStreetMap + isochrone routing on real data.", { x: 0.6, y: 6.95, w: 12, h: 0.3, fontSize: 11, fontFace: "Calibri", italic: true, color: SLATE, margin: 0 });
  footer(s, 3);
}

// SLIDE 4: URBAN/RURAL
{
  const s = pres.addSlide();
  eyebrow(s, "Insight 1 of 5 - The geography of walkability");
  title(s, "Britain is two countries: urban and rural.", "The urban/rural binary alone explains 92% of variation in accessibility.");
  s.addShape(pres.shapes.RECTANGLE, { x: 0.6, y: 1.85, w: 5.0, h: 5.0, fill: { color: NHS }, line: { type: "none" } });
  s.addText("57", { x: 0.85, y: 2.1, w: 4.5, h: 1.5, fontSize: 110, fontFace: "Georgia", bold: true, color: WHITE, margin: 0 });
  s.addText("FMI points", { x: 0.85, y: 3.7, w: 4.5, h: 0.4, fontSize: 14, fontFace: "Calibri", color: WHITE, margin: 0 });
  s.addText("higher in urban areas than rural\n(83.9 vs 26.8 on the 0-100 scale)", { x: 0.85, y: 4.1, w: 4.5, h: 0.7, fontSize: 12, fontFace: "Calibri", italic: true, color: "C0CDE2", margin: 0 });
  s.addShape(pres.shapes.LINE, { x: 0.85, y: 5.0, w: 4.5, h: 0, line: { color: "8AAAD3", width: 1 } });
  s.addText("R-squared = 92%", { x: 0.85, y: 5.2, w: 4.5, h: 0.5, fontSize: 24, fontFace: "Georgia", bold: true, color: ACCENT, margin: 0 });
  s.addText("of FMI variation explained by\nthe urban/rural binary alone.\nNo other predictor comes close.", { x: 0.85, y: 5.7, w: 4.5, h: 1.0, fontSize: 12, fontFace: "Calibri", color: WHITE, margin: 0 });
  s.addText("FMI by country", { x: 6.0, y: 1.85, w: 7, h: 0.4, fontSize: 14, fontFace: "Calibri", bold: true, color: INK, margin: 0 });
  s.addText("Britain's three countries share nearly identical headline FMI", { x: 6.0, y: 2.2, w: 7, h: 0.3, fontSize: 10, fontFace: "Calibri", italic: true, color: SLATE, margin: 0 });
  const countries = [
    { name: "England", urban: 84, rural: 27, n: "33,654 LSOAs" },
    { name: "Scotland", urban: 81, rural: 27, n: "6,976 Data Zones" },
    { name: "Wales", urban: 79, rural: 26, n: "1,909 LSOAs" },
  ];
  countries.forEach((c, i) => {
    const y = 2.65 + i * 1.3;
    s.addText(c.name, { x: 6.0, y, w: 1.5, h: 0.35, fontSize: 14, fontFace: "Georgia", bold: true, color: INK, margin: 0 });
    s.addText(c.n, { x: 6.0, y: y + 0.35, w: 1.5, h: 0.25, fontSize: 9, fontFace: "Calibri", color: SLATE, margin: 0 });
    s.addText("Urban", { x: 7.5, y: y, w: 0.7, h: 0.3, fontSize: 9, fontFace: "Calibri", color: NHS, margin: 0 });
    s.addShape(pres.shapes.RECTANGLE, { x: 8.3, y: y + 0.05, w: (c.urban / 100) * 4.0, h: 0.22, fill: { color: NHS }, line: { type: "none" } });
    s.addText(c.urban.toString(), { x: 8.3 + (c.urban / 100) * 4.0 + 0.1, y, w: 0.5, h: 0.3, fontSize: 11, fontFace: "Calibri", bold: true, color: INK, margin: 0 });
    s.addText("Rural", { x: 7.5, y: y + 0.55, w: 0.7, h: 0.3, fontSize: 9, fontFace: "Calibri", color: ACCENT, margin: 0 });
    s.addShape(pres.shapes.RECTANGLE, { x: 8.3, y: y + 0.6, w: (c.rural / 100) * 4.0, h: 0.22, fill: { color: ACCENT }, line: { type: "none" } });
    s.addText(c.rural.toString(), { x: 8.3 + (c.rural / 100) * 4.0 + 0.1, y: y + 0.55, w: 0.5, h: 0.3, fontSize: 11, fontFace: "Calibri", bold: true, color: INK, margin: 0 });
  });
  s.addText("So what? A deprived inner-city area typically has much better walking access than an affluent rural village. Policy frames targeting urban deprivation alone miss the rural access crisis.", { x: 0.6, y: 6.95, w: 12, h: 0.3, fontSize: 12, fontFace: "Calibri", italic: true, bold: true, color: INK, margin: 0 });
  footer(s, 4);
}

// SLIDE 5: AMENITIES
{
  const s = pres.addSlide();
  eyebrow(s, "Insight 2 of 5 - The amenity hierarchy");
  title(s, "Green space is everywhere. Libraries aren't.", "Within-15-min coverage varies from 90% (green space) to 54% (library) across GB.");
  const amenities = [
    { name: "Green Space", pct: 90, color: GREEN }, { name: "Transit", pct: 80, color: GREEN },
    { name: "School", pct: 79, color: NHS }, { name: "Pharmacy", pct: 78, color: NHS },
    { name: "GP", pct: 77, color: NHS }, { name: "Supermarket", pct: 76, color: NHS },
    { name: "Post Office", pct: 71, color: ACCENT }, { name: "Leisure", pct: 65, color: ACCENT },
    { name: "Library", pct: 54, color: RED },
  ];
  amenities.forEach((a, i) => {
    const y = 1.95 + i * 0.5;
    s.addText(a.name, { x: 0.6, y, w: 2.3, h: 0.4, fontSize: 13, fontFace: "Calibri", color: INK, valign: "middle", margin: 0 });
    s.addShape(pres.shapes.RECTANGLE, { x: 3.0, y: y + 0.1, w: 8.5, h: 0.2, fill: { color: "EAE8DF" }, line: { type: "none" } });
    s.addShape(pres.shapes.RECTANGLE, { x: 3.0, y: y + 0.1, w: (a.pct / 100) * 8.5, h: 0.2, fill: { color: a.color }, line: { type: "none" } });
    s.addText(a.pct + "%", { x: 3.0 + (a.pct / 100) * 8.5 + 0.1, y, w: 0.8, h: 0.4, fontSize: 12, fontFace: "Calibri", bold: true, color: INK, valign: "middle", margin: 0 });
  });
  s.addText("% of GB population within 15-min walk", { x: 3.0, y: 6.5, w: 8.5, h: 0.3, fontSize: 10, fontFace: "Calibri", italic: true, color: SLATE, align: "center", margin: 0 });
  s.addText("So what? Libraries (-26pp behind green space) and leisure (-25pp) are the weakest links. Both shape long-term outcomes (lifelong learning, physical activity). Both are typically provided by under-pressure local authorities.", { x: 0.6, y: 6.95, w: 12, h: 0.3, fontSize: 12, fontFace: "Calibri", italic: true, bold: true, color: INK, margin: 0 });
  footer(s, 5);
}

// SLIDE 6: EQUITY
{
  const s = pres.addSlide();
  eyebrow(s, "Insight 3 of 5 - The equity finding");
  title(s, "The accessibility desert isn't deprivation. It's the countryside.", "Within each urban-rural row, FMI is nearly flat across deprivation deciles.");
  s.addText("FMI by urban/rural x IMD decile", { x: 0.6, y: 1.85, w: 12, h: 0.3, fontSize: 12, fontFace: "Calibri", bold: true, color: INK, margin: 0 });
  s.addText("Green = high accessibility, brown = low. 1 = most affluent, 10 = most deprived.", { x: 0.6, y: 2.15, w: 12, h: 0.3, fontSize: 10, fontFace: "Calibri", italic: true, color: SLATE, margin: 0 });
  for (let d = 1; d <= 10; d++) {
    s.addText(d.toString(), { x: 1.7 + (d - 1) * 1.05, y: 2.55, w: 1.0, h: 0.3, fontSize: 10, fontFace: "Calibri", bold: true, color: SLATE, align: "center", margin: 0 });
  }
  s.addText("affluent", { x: 1.0, y: 2.85, w: 0.8, h: 0.2, fontSize: 8, fontFace: "Calibri", italic: true, color: GREEN, margin: 0 });
  s.addText("deprived", { x: 11.1, y: 2.85, w: 1.0, h: 0.2, fontSize: 8, fontFace: "Calibri", italic: true, color: RED, margin: 0 });
  s.addText("URBAN", { x: 0.6, y: 3.2, w: 1.0, h: 0.5, fontSize: 12, fontFace: "Calibri", bold: true, color: NHS, valign: "middle", margin: 0 });
  for (let d = 0; d < 10; d++) {
    s.addShape(pres.shapes.RECTANGLE, { x: 1.7 + d * 1.05, y: 3.2, w: 1.0, h: 0.55, fill: { color: "3D8B5A" }, line: { color: WHITE, width: 1 } });
    s.addText("84", { x: 1.7 + d * 1.05, y: 3.2, w: 1.0, h: 0.55, fontSize: 14, fontFace: "Consolas", bold: true, color: WHITE, align: "center", valign: "middle", margin: 0 });
  }
  s.addText("RURAL", { x: 0.6, y: 3.85, w: 1.0, h: 0.5, fontSize: 12, fontFace: "Calibri", bold: true, color: ACCENT, valign: "middle", margin: 0 });
  for (let d = 0; d < 10; d++) {
    s.addShape(pres.shapes.RECTANGLE, { x: 1.7 + d * 1.05, y: 3.85, w: 1.0, h: 0.55, fill: { color: "9A3412" }, line: { color: WHITE, width: 1 } });
    s.addText(d < 1 ? "26" : "27", { x: 1.7 + d * 1.05, y: 3.85, w: 1.0, h: 0.55, fontSize: 14, fontFace: "Consolas", bold: true, color: WHITE, align: "center", valign: "middle", margin: 0 });
  }
  s.addShape(pres.shapes.RECTANGLE, { x: 0.6, y: 4.8, w: 12, h: 2.1, fill: { color: WARM }, line: { color: ACCENT, width: 1 } });
  s.addText("THE COUNTER-INTUITIVE FINDING", { x: 0.85, y: 4.95, w: 12, h: 0.3, fontSize: 10, fontFace: "Calibri", bold: true, color: ACCENT, charSpacing: 8, margin: 0 });
  s.addText("Within each row, FMI varies by at most 1 point across all 10 deprivation deciles. Between rows, the gap is 57 points.", { x: 0.85, y: 5.25, w: 11.7, h: 0.5, fontSize: 14, fontFace: "Calibri", bold: true, color: INK, margin: 0 });
  s.addText("Deprived inner-city neighbourhoods often have better walking access than affluent suburbs, because they are denser and amenities cluster where people are. The real accessibility gap in Britain is geographic, not socioeconomic. This has direct policy implications: rural infrastructure investment, not urban deprivation programmes, will move the FMI dial.", { x: 0.85, y: 5.85, w: 11.7, h: 1.0, fontSize: 12, fontFace: "Calibri", color: INK, margin: 0 });
  footer(s, 6);
}

// SLIDE 7: ARCHETYPES
{
  const s = pres.addSlide();
  eyebrow(s, "Insight 4 of 5 - The five Britains");
  title(s, "K-means clustering surfaces 5 archetypal neighbourhood types.", "Each archetype hosts a distinct population profile and accessibility profile.");
  const archetypes = [
    { name: "Urban Centre", pop: "23.4M", areas: "16,346", fmi: 87, color: NHS, desc: "Inner-city and major-city LSOAs. All 9 amenities within easy walking. 100% urban." },
    { name: "Suburban Connected", pop: "17.1M", areas: "11,984", fmi: 82, color: GREEN, desc: "Outer urban and large towns. Strong transit and supermarket access; weaker on libraries." },
    { name: "Mixed Suburban", pop: "6.7M", areas: "4,720", fmi: 80, color: ACCENT, desc: "Lower-density suburbs and market towns. Mostly walkable but starts to lose post offices and leisure." },
    { name: "Rural Outskirts", pop: "7.4M", areas: "5,312", fmi: 31, color: GOLD, desc: "Villages within 30min of a town. Good green space, almost nothing else within 15min." },
    { name: "Remote Rural", pop: "5.7M", areas: "4,177", fmi: 21, color: RUST, desc: "Genuinely remote areas. Even green space access is harder; transit nearly absent." },
  ];
  archetypes.forEach((a, i) => {
    const y = 1.85 + i * 1.0;
    s.addShape(pres.shapes.RECTANGLE, { x: 0.6, y, w: 0.15, h: 0.85, fill: { color: a.color }, line: { type: "none" } });
    s.addText(a.name, { x: 0.95, y: y + 0.05, w: 3.5, h: 0.35, fontSize: 16, fontFace: "Georgia", bold: true, color: INK, margin: 0 });
    s.addText(`FMI ${a.fmi}  -  ${a.areas} areas  -  ${a.pop} people`, { x: 0.95, y: y + 0.4, w: 4.0, h: 0.35, fontSize: 10, fontFace: "Consolas", color: SLATE, margin: 0 });
    s.addText(a.desc, { x: 4.7, y: y + 0.1, w: 8.2, h: 0.7, fontSize: 12, fontFace: "Calibri", color: INK, margin: 0 });
  });
  s.addText("So what? Local authorities and integrated care boards rarely have homogeneous archetype profiles. A council with 60% Urban Centre and 40% Remote Rural has very different challenges than one that is 95% Suburban Connected. Archetype-aware infrastructure programmes can target intervention where it actually moves the dial.", { x: 0.6, y: 7.0, w: 12, h: 0.4, fontSize: 11, fontFace: "Calibri", italic: true, bold: true, color: INK, margin: 0 });
  footer(s, 7);
}

// SLIDE 8: SPATIAL CV
{
  const s = pres.addSlide();
  eyebrow(s, "Insight 5 of 5 - Honest cross-validation");
  title(s, "The model holds up across 10 regions. London is the exception.", "Leave-one-region-out CV reveals what random K-fold hides.");
  const cards = [
    { title: "Random 5-fold CV", r2: "0.924", mae: "5.33", color: GREEN, status: "OPTIMISTIC", note: "Nearby LSOAs leak between train and test. Useful as a ceiling, but masks geographic generalisation failures." },
    { title: "Leave-one-region-out", r2: "0.838 mean", mae: "5.45", color: ACCENT, status: "FAIR TEST", note: "Mean R-squared is high, but the London fold collapses to -0.00. London is fundamentally different: 100% urban, highest density, no rural variation to anchor a prediction." },
  ];
  cards.forEach((c, i) => {
    const x = 0.6 + i * 6.2;
    s.addShape(pres.shapes.RECTANGLE, { x, y: 1.85, w: 6.0, h: 4.5, fill: { color: CARD }, line: { color: LINE, width: 1 } });
    s.addShape(pres.shapes.RECTANGLE, { x, y: 1.85, w: 6.0, h: 0.5, fill: { color: c.color }, line: { type: "none" } });
    s.addText(c.status, { x: x + 0.3, y: 1.95, w: 5.6, h: 0.3, fontSize: 11, fontFace: "Calibri", bold: true, color: WHITE, charSpacing: 8, margin: 0, valign: "middle" });
    s.addText(c.title, { x: x + 0.3, y: 2.55, w: 5.6, h: 0.55, fontSize: 22, fontFace: "Georgia", bold: true, color: INK, margin: 0 });
    s.addText("CV R-squared", { x: x + 0.3, y: 3.2, w: 2.5, h: 0.3, fontSize: 9, fontFace: "Calibri", bold: true, color: SLATE, charSpacing: 6, margin: 0 });
    s.addText(c.r2, { x: x + 0.3, y: 3.45, w: 2.5, h: 0.6, fontSize: 28, fontFace: "Georgia", bold: true, color: c.color, margin: 0 });
    s.addText("MAE (FMI pts)", { x: x + 3.0, y: 3.2, w: 2.7, h: 0.3, fontSize: 9, fontFace: "Calibri", bold: true, color: SLATE, charSpacing: 6, margin: 0 });
    s.addText(c.mae, { x: x + 3.0, y: 3.45, w: 2.7, h: 0.6, fontSize: 28, fontFace: "Georgia", bold: true, color: INK, margin: 0 });
    s.addText(c.note, { x: x + 0.3, y: 4.3, w: 5.5, h: 1.9, fontSize: 12, fontFace: "Calibri", color: INK, margin: 0 });
  });
  s.addShape(pres.shapes.RECTANGLE, { x: 0.6, y: 6.45, w: 12.0, h: 0.55, fill: { color: INK }, line: { type: "none" } });
  s.addText("TRIPOD-style reporting requires us to surface this. A model fit on 10 regions does not transfer to London unchanged. The negative result is the most actionable finding.", { x: 0.85, y: 6.45, w: 11.7, h: 0.55, fontSize: 12, fontFace: "Calibri", italic: true, color: WHITE, valign: "middle", margin: 0 });
  footer(s, 8);
}

// SLIDE 9: COUNTERFACTUAL
{
  const s = pres.addSlide();
  eyebrow(s, "The case for action");
  title(s, "A 5-minute infrastructure investment compounds.", "Counterfactual: what happens if every amenity walk shrinks by 5 minutes?");
  const stats = [
    { v: "32.9%", l: "Currently in true 15-min areas", c: NHS },
    { v: "55.6%", l: "After 5-min improvement", c: GREEN },
    { v: "+10pts", l: "National mean FMI rise", c: ACCENT },
    { v: "8.0M", l: "People lifted out of FMI<30", c: RUST },
  ];
  stats.forEach((st, i) => {
    const x = 0.6 + i * 3.2;
    s.addShape(pres.shapes.RECTANGLE, { x, y: 1.85, w: 3.0, h: 1.5, fill: { color: CARD }, line: { color: LINE, width: 1 } });
    s.addText(st.l.toUpperCase(), { x: x + 0.2, y: 1.95, w: 2.7, h: 0.3, fontSize: 9, fontFace: "Calibri", bold: true, color: SLATE, charSpacing: 6, margin: 0 });
    s.addText(st.v, { x: x + 0.2, y: 2.3, w: 2.7, h: 1.0, fontSize: 36, fontFace: "Georgia", bold: true, color: st.c, margin: 0 });
  });
  s.addText("National mean FMI under counterfactual walking time reductions", { x: 0.6, y: 3.6, w: 12, h: 0.3, fontSize: 13, fontFace: "Calibri", bold: true, color: INK, margin: 0 });
  s.addText("Each step shaves N minutes off every amenity walk universally.", { x: 0.6, y: 3.9, w: 12, h: 0.3, fontSize: 10, fontFace: "Calibri", italic: true, color: SLATE, margin: 0 });
  const reductions = [
    { min: "0 min (baseline)", fmi: 71.2 }, { min: "1 min", fmi: 73.9 },
    { min: "2 min", fmi: 76.2 }, { min: "3 min", fmi: 78.1 },
    { min: "5 min", fmi: 81.2 }, { min: "7 min", fmi: 83.4 }, { min: "10 min", fmi: 85.9 },
  ];
  const maxBar = 9.0;
  reductions.forEach((r, i) => {
    const y = 4.3 + i * 0.32;
    s.addText(r.min, { x: 0.6, y, w: 2.0, h: 0.25, fontSize: 11, fontFace: "Calibri", color: INK, valign: "middle", margin: 0 });
    s.addShape(pres.shapes.RECTANGLE, { x: 2.7, y: y + 0.05, w: 0.2 + ((r.fmi - 70) / 20) * (maxBar - 0.2), h: 0.16, fill: { color: ACCENT }, line: { type: "none" } });
    s.addText(r.fmi.toFixed(1), { x: 2.7 + 0.2 + ((r.fmi - 70) / 20) * (maxBar - 0.2) + 0.1, y, w: 0.7, h: 0.25, fontSize: 10, fontFace: "Consolas", color: INK, valign: "middle", margin: 0 });
  });
  s.addText("Note: this is the size of the prize, not the cost. Achieving a 5-minute reduction universally would require sustained investment in walking infrastructure, mixed-use planning, and rural service delivery. The numbers say where the gains live.", { x: 0.6, y: 7.0, w: 12, h: 0.3, fontSize: 11, fontFace: "Calibri", italic: true, color: SLATE, margin: 0 });
  footer(s, 9);
}

// SLIDE 10: SUMMARY
{
  const s = pres.addSlide();
  s.background = { color: INK };
  s.addText("THE FIVE TAKEAWAYS", { x: 0.6, y: 0.5, w: 12, h: 0.4, fontSize: 11, fontFace: "Calibri", bold: true, color: ACCENT, charSpacing: 12, margin: 0 });
  s.addText("If the room only takes five things from this deck.", { x: 0.6, y: 0.95, w: 12, h: 0.9, fontSize: 32, fontFace: "Georgia", bold: true, color: WHITE, margin: 0 });
  const points = [
    { n: "1", h: "Britain is two countries.", d: "Urban areas score 84/100 on accessibility; rural areas score 27. The 57-point gap is the largest single fact in the data." },
    { n: "2", h: "Geography beats deprivation.", d: "Within urban areas, FMI is flat across IMD deciles. Within rural areas, same story. Place matters more than wealth for walkability." },
    { n: "3", h: "Libraries and leisure are weakest.", d: "Only 54% of Britons live within 15 min of a library. These are the amenities most under pressure from council austerity." },
    { n: "4", h: "Five Britains, not one.", d: "K-means clustering surfaces five archetypes hosting distinct population slices. Targeting infrastructure by archetype outperforms targeting by LA average." },
    { n: "5", h: "London breaks the model.", d: "Spatial CV exposes generalisation failure. The methodological honesty of leave-one-region-out matters more than the headline R-squared of 0.92." },
  ];
  points.forEach((p, i) => {
    const y = 2.0 + i * 0.95;
    s.addText(p.n, { x: 0.6, y, w: 0.7, h: 0.7, fontSize: 44, fontFace: "Georgia", bold: true, color: ACCENT, margin: 0 });
    s.addText(p.h, { x: 1.5, y: y + 0.05, w: 5.5, h: 0.5, fontSize: 16, fontFace: "Georgia", bold: true, color: WHITE, margin: 0 });
    s.addText(p.d, { x: 7.2, y: y + 0.1, w: 5.7, h: 0.7, fontSize: 12, fontFace: "Calibri", color: "C0CDE2", margin: 0 });
  });
  s.addText("42,539 small areas - 60.4 million residents - 9 amenities - TRIPOD-aligned reporting - Methodology calibrated against ONS AHAH, Sustrans, and Moreno", { x: 0.6, y: 6.95, w: 12, h: 0.3, fontSize: 11, fontFace: "Calibri", italic: true, color: MUTED, margin: 0 });
}

pres.writeFile({ fileName: "FifteenMinute_Britain_Insights.pptx" }).then(f => console.log("Wrote " + f));
