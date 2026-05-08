const { Presentation, PresentationFile } = await import("@oai/artifact-tool");

const OUT = new URL("./final/Kushagra_Tiwari_Project_Vaani_Digital_Blueprint_Finalization_Sheets_EDITABLE.pptx", import.meta.url);
const PREVIEW_DIR = new URL("./scratch/blueprint_style_previews/", import.meta.url);

const presentation = Presentation.create({
  slideSize: { width: 1376, height: 768 },
});

const W = 1376;
const H = 768;
const C = {
  navy: "#0A2342",
  navy2: "#12385D",
  ink: "#16202A",
  muted: "#5B6773",
  cyan: "#39C5CE",
  cyan2: "#A9EEF2",
  orange: "#F36F21",
  orange2: "#FFD9BF",
  green: "#2E8B57",
  grid: "#DFE7E9",
  grid2: "#EEF3F4",
  paper: "#FBFCFA",
  white: "#FFFFFF",
};

const meta = "Kushagra Tiwari  |  Scholar No: 2211002141  |  Sub Code: PLN4201  |  B.Plan Thesis (2026)";

function shape(slide, x, y, w, h, fill = C.white, line = C.grid, geometry = "rect", radius = true) {
  const s = slide.shapes.add({
    geometry: radius ? "roundRect" : geometry,
    position: { left: x, top: y, width: w, height: h },
    fill,
    line: { style: "solid", fill: line, width: 1 },
  });
  return s;
}

function t(slide, text, x, y, w, h, opts = {}) {
  const s = slide.shapes.add({
    geometry: "rect",
    position: { left: x, top: y, width: w, height: h },
    fill: "#FFFFFF00",
    line: { width: 0, fill: "#FFFFFF00" },
  });
  s.text = text;
  s.text.typeface = opts.face || "Aptos";
  s.text.fontSize = opts.size || 18;
  s.text.color = opts.color || C.ink;
  s.text.bold = !!opts.bold;
  s.text.alignment = opts.align || "left";
  s.text.verticalAlignment = opts.valign || "top";
  s.text.insets = { left: 2, right: 2, top: 1, bottom: 1 };
  s.text.autoFit = "shrinkText";
  return s;
}

function line(slide, x1, y1, x2, y2, color = C.navy, width = 2) {
  const dx = x2 - x1;
  const dy = y2 - y1;
  const s = slide.shapes.add({
    geometry: "rect",
    position: { left: x1, top: y1, width: Math.max(1, Math.abs(dx) || width), height: Math.max(1, Math.abs(dy) || width), rotation: 0 },
    fill: color,
    line: { width: 0, fill: color },
  });
  if (Math.abs(dx) >= Math.abs(dy)) {
    s.position = { left: Math.min(x1, x2), top: y1, width: Math.abs(dx), height: width };
  } else {
    s.position = { left: x1, top: Math.min(y1, y2), width, height: Math.abs(dy) };
  }
  return s;
}

function grid(slide) {
  slide.background.fill = C.paper;
  for (let x = 0; x <= W; x += 24) line(slide, x, 0, x, H, C.grid2, 1);
  for (let y = 0; y <= H; y += 24) line(slide, 0, y, W, y, C.grid2, 1);
  for (let x = 0; x <= W; x += 120) line(slide, x, 0, x, H, C.grid, 1);
  for (let y = 0; y <= H; y += 120) line(slide, 0, y, W, y, C.grid, 1);
  shape(slide, 18, 16, W - 36, H - 32, "#FFFFFF00", "#B8C6CC", "rect", false);
}

function footer(slide, sheetNo) {
  shape(slide, 0, H - 44, W, 44, C.navy, C.navy, "rect", false);
  t(slide, meta, 38, H - 31, 850, 20, { size: 12, color: C.white, bold: true });
  t(slide, `Sheet No. ${sheetNo}`, W - 190, H - 31, 150, 20, { size: 12, color: C.white, bold: true, align: "right" });
  shape(slide, W - 44, H - 44, 44, 44, C.orange, C.orange, "rect", false);
}

function title(slide, main, sub, sheetNo) {
  grid(slide);
  footer(slide, sheetNo);
  t(slide, main, 44, 38, 980, 34, { size: 29, bold: true, color: C.navy, face: "Aptos Display" });
  if (sub) t(slide, sub, 46, 78, 1040, 23, { size: 15, color: C.muted });
}

function card(slide, x, y, w, h, head, body, opts = {}) {
  shape(slide, x, y, w, h, opts.fill || C.white, opts.line || "#B7C8CF");
  if (opts.bar !== false) shape(slide, x, y, 5, h, opts.accent || C.cyan, opts.accent || C.cyan, "rect", false);
  t(slide, head, x + 16, y + 12, w - 28, 22, { size: opts.headSize || 15, bold: true, color: opts.headColor || C.navy });
  t(slide, body, x + 16, y + 41, w - 28, h - 48, { size: opts.bodySize || 11.5, color: opts.bodyColor || C.ink });
}

function metric(slide, x, y, label, value, color = C.orange) {
  shape(slide, x, y, 245, 58, C.white, C.cyan);
  t(slide, value, x + 14, y + 8, 92, 33, { size: 29, bold: true, color });
  t(slide, label, x + 112, y + 13, 118, 32, { size: 11.5, bold: true, color: C.navy });
}

function waveform(slide, x, y, w, h, color = C.navy) {
  const steps = 46;
  const base = y + h / 2;
  for (let i = 0; i < steps; i++) {
    const xx = x + (i / steps) * w;
    const amp = Math.abs(Math.sin(i * 0.55) * Math.cos(i * 0.17)) * h * (0.15 + i / steps * 0.7);
    line(slide, xx, base - amp / 2, xx, base + amp / 2, i % 7 === 0 ? C.orange : color, 2);
  }
}

function city(slide, x, y, w, h) {
  const widths = [32, 46, 28, 54, 38, 70, 42, 30, 58, 26, 46, 34];
  let cur = x;
  widths.forEach((bw, i) => {
    const bh = 35 + ((i * 37) % 130);
    shape(slide, cur, y + h - bh, bw, bh, "#FFFFFF00", C.navy, "rect", false);
    for (let wy = y + h - bh + 12; wy < y + h - 8; wy += 18) line(slide, cur + 8, wy, cur + bw - 8, wy, C.cyan, 1);
    cur += bw + 12;
  });
}

function flow(slide, x, y, labels, colors = [C.white, "#EAF8FA", "#FFF1E6"]) {
  const gap = 26;
  const bw = 155;
  labels.forEach((label, i) => {
    shape(slide, x + i * (bw + gap), y, bw, 80, colors[i % colors.length], i % 2 ? C.cyan : C.orange);
    t(slide, label[0], x + i * (bw + gap) + 10, y + 12, bw - 20, 22, { size: 14, bold: true, color: C.navy, align: "center" });
    t(slide, label[1], x + i * (bw + gap) + 12, y + 39, bw - 24, 30, { size: 9.5, color: C.ink, align: "center" });
    if (i < labels.length - 1) {
      line(slide, x + i * (bw + gap) + bw + 4, y + 40, x + (i + 1) * (bw + gap) - 8, y + 40, C.navy, 2);
      shape(slide, x + (i + 1) * (bw + gap) - 15, y + 34, 12, 12, C.orange, C.orange, "ellipse");
    }
  });
}

function table(slide, x, y, w, rowH, headers, rows, colWs) {
  const cols = headers.length;
  const total = colWs.reduce((a, b) => a + b, 0);
  let cx = x;
  headers.forEach((h, i) => {
    const cw = (colWs[i] / total) * w;
    shape(slide, cx, y, cw, rowH, i % 2 ? C.cyan : C.navy, i % 2 ? C.cyan : C.navy, "rect", false);
    t(slide, h, cx + 8, y + 7, cw - 16, rowH - 12, { size: 11, bold: true, color: C.white });
    cx += cw;
  });
  rows.forEach((row, r) => {
    cx = x;
    row.forEach((v, i) => {
      const cw = (colWs[i] / total) * w;
      shape(slide, cx, y + rowH * (r + 1), cw, rowH, r % 2 ? "#F8FBFC" : C.white, "#C9D8DE", "rect", false);
      t(slide, v, cx + 8, y + rowH * (r + 1) + 7, cw - 16, rowH - 12, { size: 10.2, color: C.ink });
      cx += cw;
    });
  });
}

function makeSlides() {
  {
    const slide = presentation.slides.add();
    grid(slide); footer(slide, 1);
    city(slide, 130, 115, 420, 195);
    waveform(slide, 545, 120, 610, 190, C.navy);
    t(slide, "Designing Digital Public Infrastructure at ARTPARK, IISc", 120, 382, 900, 38, { size: 28, bold: true, color: C.navy, face: "Aptos Display" });
    t(slide, "A 6-month Product Analyst internship on Project Vaani: India's largest multilingual speech dataset", 122, 424, 900, 24, { size: 16, color: C.muted });
    shape(slide, 120, 480, 1120, 95, C.white, C.cyan);
    t(slide, "Internship Finalization Sheets", 145, 502, 360, 24, { size: 18, bold: true, color: C.orange });
    t(slide, "Name: Kushagra Tiwari", 145, 534, 280, 22, { size: 15, bold: true, color: C.navy });
    t(slide, "Scholar No.: 2211002141", 455, 534, 300, 22, { size: 15, bold: true, color: C.navy });
    t(slide, "Organisation: ARTPARK, IISc Bangalore  |  Project: Project Vaani", 785, 534, 410, 22, { size: 13.5, bold: true, color: C.navy });
  }
  {
    const slide = presentation.slides.add();
    title(slide, "Project Vaani is a societal-scale engineering endeavour.", "Scale, public value, and why a planning student should care.", 2);
    shape(slide, 110, 160, 280, 360, "#FFFFFF00", C.navy, "rect", false);
    for (let i = 0; i < 110; i++) shape(slide, 130 + (i % 13) * 16, 190 + Math.floor(i / 13) * 19, 5, 5, C.navy, C.navy, "ellipse");
    t(slide, "INDIA", 190, 540, 110, 22, { size: 18, bold: true, color: C.navy, align: "center" });
    metric(slide, 540, 160, "Hours of speech data collected", "31,200+");
    metric(slide, 540, 245, "Indian languages including low-resource languages", "109");
    metric(slide, 540, 330, "Districts covered across all states", "165");
    metric(slide, 540, 415, "Open-sourced public release", "Phase 1&2");
    card(slide, 875, 165, 330, 275, "Why it matters", "The mission is not only dataset creation. It is about making Indian language communities visible to AI systems that will shape future public digital services.", { accent: C.orange });
    card(slide, 875, 470, 330, 92, "Planning lens", "Language representation is a service-access issue, especially for civic support, welfare, health, transport, and emergency communication.", { accent: C.cyan });
  }
  {
    const slide = presentation.slides.add();
    title(slide, "The intersection of linguistic exclusion, data gaps, and planning disconnects.", "This is the core problem statement I can explain in viva.", 3);
    [["Linguistic\\nExclusion", 300, 280, "#0A234290"], ["Data\\nGaps", 470, 280, "#39C5CE90"], ["Planning\\nDisconnects", 385, 420, "#F36F2190"]].forEach(([label, x, y, fill]) => {
      shape(slide, x, y, 210, 210, fill, "#FFFFFF", "ellipse");
      t(slide, label.replaceAll("\\n", "\n"), x + 34, y + 76, 142, 56, { size: 18, bold: true, color: C.white, align: "center", valign: "middle" });
    });
    shape(slide, 392, 354, 165, 82, "#FFFFFFCC", C.white);
    t(slide, "Inclusive\nLanguage\nInfrastructure", 410, 366, 130, 52, { size: 15, bold: true, color: C.navy, align: "center" });
    card(slide, 810, 170, 410, 90, "P1 - AI Language Exclusion", "Citizens speak hundreds of languages and dialects. AI trained only on dominant languages misses their real service needs.", { accent: C.navy });
    card(slide, 810, 295, 410, 90, "P2 - Data Pipeline Gaps", "Large-scale multilingual data needs structured monitoring, vendor governance, and quality control.", { accent: C.cyan });
    card(slide, 810, 420, 410, 90, "P3 - Planning-Tech Disconnect", "Urban planning often treats AI as outside its domain, even though digital services now mediate civic access.", { accent: C.orange });
  }
  {
    const slide = presentation.slides.add();
    title(slide, "Managing AI data pipelines is a 21st-century urban planning practice.", "The design and governance of AI/ML data infrastructure is a new planning responsibility.", 4);
    shape(slide, 105, 180, 440, 300, C.white, C.navy);
    city(slide, 145, 235, 320, 165);
    t(slide, "Urban systems", 230, 415, 190, 24, { size: 19, bold: true, color: C.navy, align: "center" });
    t(slide, "=", 635, 290, 70, 70, { size: 64, bold: true, color: C.orange, align: "center", valign: "middle" });
    shape(slide, 790, 180, 440, 300, C.white, C.cyan);
    flow(slide, 830, 265, [["Data", "collect"], ["QC", "validate"], ["Model", "learn"]], [C.white, "#EAF8FA", "#FFF1E6"]);
    t(slide, "AI data systems", 905, 415, 220, 24, { size: 19, bold: true, color: C.navy, align: "center" });
    card(slide, 115, 535, 520, 72, "Action 1", "AI infrastructure is public infrastructure when citizens use AI-enabled services.", { accent: C.navy });
    card(slide, 705, 535, 520, 72, "Action 2", "Language equity becomes urban equity when voice systems are used for civic services.", { accent: C.orange });
  }
  {
    const slide = presentation.slides.add();
    title(slide, "Role of Product Analyst Intern: governing feedback loops of enterprise AI.", "My role was technology-oriented, but explainable through product and planning logic.", 5);
    const cx = 420, cy = 360;
    ["Data delivery", "QC design", "Reviewer UX", "Automation", "Vendor feedback", "Dashboard"].forEach((label, i) => {
      const ang = (Math.PI * 2 * i) / 6 - Math.PI / 2;
      const x = cx + Math.cos(ang) * 210;
      const y = cy + Math.sin(ang) * 145;
      shape(slide, x - 75, y - 32, 150, 64, i % 2 ? "#EAF8FA" : "#FFF1E6", i % 2 ? C.cyan : C.orange);
      t(slide, label, x - 62, y - 10, 124, 22, { size: 13, bold: true, color: C.navy, align: "center" });
      line(slide, cx, cy, x, y, "#B8C6CC", 2);
    });
    shape(slide, cx - 82, cy - 46, 164, 92, C.navy, C.navy);
    t(slide, "Project Vaani\nInternship Loop", cx - 70, cy - 30, 140, 60, { size: 15, bold: true, color: C.white, align: "center" });
    card(slide, 795, 180, 390, 300, "Core responsibilities", "Monitor multilingual data pipelines\nDesign UX for QC systems\nBuild N8N workflow logic\nSupport vendor evaluation\nFrame quality metrics and reviewer evidence\nConnect technical work to planning equity", { bodySize: 14, accent: C.cyan });
  }
  {
    const slide = presentation.slides.add();
    title(slide, "The Project Vaani data pipeline architecture.", "A clear flow from submitted speech data to public research value.", 6);
    flow(slide, 95, 235, [
      ["Vendor\nSubmission", "raw data from Megdap, Karya, Uber, Tech Mahindra"],
      ["Automated\nValidation", "schema, naming, metadata, duplicate checks"],
      ["10% Manual\nQC Sampling", "audio + transcript assessment"],
      ["Feedback\nIntegration", "error tagging, rework, vendor scorecard"],
      ["Open-source\nRelease", "published dataset for research and AI"],
    ], [C.white, "#EAF8FA", "#FFF1E6"]);
    card(slide, 165, 470, 460, 110, "Human explanation", "This is the pipeline I can explain in one minute: data comes from vendors, is checked through rules and reviewers, receives feedback, then becomes a cleaner research resource.", { accent: C.orange });
    card(slide, 720, 470, 460, 110, "AI/ML contribution", "AI signals sit between automated validation and manual QC: WER, CER, language confidence, noise, silence, clipping, and risk score.", { accent: C.cyan });
  }
  {
    const slide = presentation.slides.add();
    title(slide, "BhashaSetu: minimising cognitive load through UX engineering.", "Context: internal QC platform for reviewers working with multilingual audio.", 7);
    shape(slide, 150, 205, 430, 330, C.white, C.cyan);
    ["Audio controls", "Transcript check", "Metadata", "Reason code", "Decision"].forEach((label, i) => {
      shape(slide, 235 + i * 42, 245 + i * 48, 250 - i * 38, 32, i % 2 ? "#EAF8FA" : "#FFF1E6", i % 2 ? C.cyan : C.orange);
      t(slide, label, 250 + i * 42, 253 + i * 48, 180 - i * 28, 16, { size: 10, bold: true, color: C.navy, align: "center" });
    });
    card(slide, 710, 185, 430, 115, "UX interventions", "Progressive disclosure for first-time users\nClear supervisor/reviewer workflows\nStructured machine-readable feedback forms", { accent: C.cyan });
    card(slide, 710, 335, 430, 115, "Planning parallel", "Just as planning forms must be usable by diverse citizens, reviewer tools must be usable by distributed teams under real constraints.", { accent: C.orange });
  }
  {
    const slide = presentation.slides.add();
    title(slide, "Structuring subjective audio review into quantifiable data.", "Research-oriented QC questionnaire: four domains that reviewers can explain and score.", 8);
    const boxes = [
      ["Domain 1: Audio Quality", "Clarity, noise level, recording environment"],
      ["Domain 2: Transcription Accuracy", "Word-level and phonetic correctness"],
      ["Domain 3: Noise & Distortion", "Background interference, clipping, reverb"],
      ["Domain 4: Speaker Clarity", "Accent variation, disfluency handling, dialect consistency"],
    ];
    boxes.forEach((b, i) => {
      const x = 160 + (i % 2) * 495;
      const y = 190 + Math.floor(i / 2) * 160;
      card(slide, x, y, 405, 110, b[0], b[1], { accent: i % 2 ? C.orange : C.cyan, headSize: 16, bodySize: 13 });
    });
    shape(slide, 260, 545, 850, 55, "#EAF8FA", C.cyan);
    t(slide, "Planning parallel: directly replicates structured community-needs assessment, but for speech-data quality.", 285, 562, 800, 22, { size: 16, bold: true, color: C.navy, align: "center" });
  }
  {
    const slide = presentation.slides.add();
    title(slide, "Evaluating Phase 3 vendors through transparent quality metrics.", "A/B comparison logic makes vendor evaluation explainable and defensible.", 9);
    table(slide, 120, 190, 820, 62, ["Metric", "Vendor A", "Vendor B", "Interpretation"], [
      ["Word Error Rate", "12%", "8%", "Lower is better"],
      ["Coverage", "45 languages", "38 languages", "Coverage must match target"],
      ["Metadata quality", "Medium", "High", "Schema quality matters"],
      ["Audio clarity", "Good", "Very good", "Signal quality affects model usefulness"],
    ], [1.2, 1, 1, 1.6]);
    shape(slide, 975, 245, 145, 145, "#2E8B5730", C.green, "ellipse");
    t(slide, "✓", 1000, 265, 95, 80, { size: 72, bold: true, color: C.green, align: "center" });
    card(slide, 960, 430, 260, 98, "Data-driven outcome", "Vendor selection can be explained through WER, coverage, metadata, audio clarity, and review evidence.", { accent: C.green });
  }
  {
    const slide = presentation.slides.add();
    title(slide, "Scaling operations through N8N workflow automation.", "Automation reduces manual coordination across outreach, onboarding, and milestones.", 10);
    shape(slide, 125, 220, 170, 78, C.white, C.navy); t(slide, "Vendor form", 150, 247, 120, 22, { size: 15, bold: true, color: C.navy, align: "center" });
    shape(slide, 380, 220, 150, 78, "#FFF1E6", C.orange); t(slide, "N8N\nTrigger", 410, 238, 90, 36, { size: 16, bold: true, color: C.orange, align: "center" });
    shape(slide, 615, 150, 220, 70, "#EAF8FA", C.cyan); t(slide, "Automated\nOutreach", 650, 168, 150, 34, { size: 14, bold: true, color: C.navy, align: "center" });
    shape(slide, 615, 270, 220, 70, "#EAF8FA", C.cyan); t(slide, "Milestone\nNotifications", 650, 288, 150, 34, { size: 14, bold: true, color: C.navy, align: "center" });
    shape(slide, 615, 390, 220, 70, "#EAF8FA", C.cyan); t(slide, "Internal Tool\nIntegration", 650, 408, 150, 34, { size: 14, bold: true, color: C.navy, align: "center" });
    line(slide, 295, 258, 380, 258, C.navy, 2);
    [185, 305, 425].forEach((yy) => line(slide, 530, 258, 615, yy, C.navy, 2));
    card(slide, 910, 230, 300, 190, "Planning parallel", "Architectural and planning systems also use automated status, approvals, notifications, and milestone tracking. N8N provides that logic for Project Vaani operations.", { accent: C.orange });
  }
  {
    const slide = presentation.slides.add();
    title(slide, "Quantifiable impact across the data delivery lifecycle.", "These are the kinds of outcomes I can defend during review.", 11);
    const impacts = [
      ["Vendor Delivery Dashboards", "Near real-time visibility into data inflow"],
      ["BhashaSetu UX Specs", "Projected reduction in QC friction"],
      ["4-Domain Questionnaire", "Objective, reproducible scoring"],
      ["N8N GTM Pipelines", "Outreach and reminders scale without manual load"],
      ["KPI Evaluation", "Structured Voice Tech challenge assessment"],
      ["Phase 3 Vendor Matrix", "Evidence-based vendor comparison"],
    ];
    impacts.forEach((it, i) => {
      const x = 105 + (i % 3) * 385;
      const y = 175 + Math.floor(i / 3) * 185;
      card(slide, x, y, 320, 120, it[0], it[1], { accent: i % 2 ? C.orange : C.cyan });
      t(slide, "□", x + 270, y + 74, 30, 30, { size: 30, color: i % 2 ? C.orange : C.cyan, bold: true });
    });
  }
  {
    const slide = presentation.slides.add();
    title(slide, "The grand synthesis: parallel competencies.", "Urban planning practice and AI product management are closer than they appear.", 12);
    table(slide, 150, 175, 1040, 58, ["Urban Planning Practice", "AI/ML Product Management", "My Internship Evidence"], [
      ["GIS data monitoring", "Vendor data pipeline monitoring", "District-language-vendor dashboards"],
      ["Participatory tools", "BhashaSetu QC tool UX", "Reviewer-friendly workflows"],
      ["Structured surveys", "QC questionnaire design", "4-domain assessment"],
      ["Procurement evaluation", "Vendor evaluation matrix", "WER and sample assessment"],
      ["Evidence-based decisions", "Data-driven analytics", "Risk scores and scorecards"],
    ], [1.2, 1.2, 1.4]);
    shape(slide, 370, 602, 640, 45, C.navy, C.navy);
    t(slide, "Thesis argument: AI infrastructure is a legitimate domain of planning practice.", 390, 615, 600, 18, { size: 16, bold: true, color: C.white, align: "center" });
  }
  {
    const slide = presentation.slides.add();
    title(slide, "Comprehensive skill acquisition matrix.", "The internship developed both a technical hemisphere and a planning hemisphere.", 13);
    shape(slide, 135, 190, 500, 365, C.white, C.orange);
    shape(slide, 740, 190, 500, 365, C.white, C.green);
    t(slide, "Technical Hemisphere", 280, 215, 220, 26, { size: 20, bold: true, color: C.orange, align: "center" });
    t(slide, "Planning Hemisphere", 900, 215, 220, 26, { size: 20, bold: true, color: C.green, align: "center" });
    ["AI/ML dataset pipeline", "N8N automation", "Speech quality metrics", "BhashaSetu UX", "Product analytics", "Vendor evaluation"].forEach((txt, i) => card(slide, 175, 260 + i * 43, 210, 32, txt, "", { bar: false, headSize: 10, fill: "#FFF7F0", line: C.orange }));
    ["Inclusive UX", "Evidence-based policy", "Stakeholder coordination", "Urban informatics", "Service access equity", "Dashboard thinking"].forEach((txt, i) => card(slide, 780, 260 + i * 43, 230, 32, txt, "", { bar: false, headSize: 10, fill: "#F0FAF5", line: C.green }));
    for (let i = 0; i < 18; i++) {
      const x1 = 425 + (i % 3) * 45, y1 = 285 + Math.floor(i / 3) * 38;
      const x2 = 1040 + (i % 3) * 45, y2 = 285 + Math.floor(i / 3) * 38;
      line(slide, x1, y1, x1 + 25, y1 + 18, C.orange, 2);
      line(slide, x2, y2, x2 + 25, y2 + 18, C.green, 2);
      shape(slide, x1, y1, 9, 9, C.orange, C.orange, "ellipse");
      shape(slide, x2, y2, 9, 9, C.green, C.green, "ellipse");
    }
  }
  {
    const slide = presentation.slides.add();
    title(slide, "Navigating a national stakeholder ecosystem.", "Project Vaani is not one tool; it is a network of institutions, vendors, reviewers, and researchers.", 14);
    shape(slide, 585, 320, 190, 95, C.navy, C.navy);
    t(slide, "Project\nVaani", 620, 342, 120, 45, { size: 22, bold: true, color: C.white, align: "center" });
    const nodes = [
      ["Google\nsupporter", 585, 150],
      ["ARTPARK + IISc\nhost institution", 150, 320],
      ["Megdap + Karya\nvendors", 260, 520],
      ["Uber + Tech Mahindra\nPhase 3 evaluation", 585, 555],
      ["IISc Spire Lab\nchallenge partners", 1010, 320],
      ["MANIT Bhopal\nacademic guide", 940, 520],
    ];
    nodes.forEach(([label, x, y], i) => {
      shape(slide, x, y, 210, 66, i % 2 ? "#EAF8FA" : "#FFF1E6", i % 2 ? C.cyan : C.orange);
      t(slide, label, x + 10, y + 13, 190, 35, { size: 13, bold: true, color: C.navy, align: "center" });
      line(slide, x + 105, y + 33, 680, 368, "#9DB0B8", 2);
    });
    t(slide, "My role: translate between product needs, QC logic, vendor realities, and planning meaning.", 260, 665, 850, 25, { size: 16, bold: true, color: C.navy, align: "center" });
  }
  {
    const slide = presentation.slides.add();
    title(slide, "The future of the digital city requires urban AI observatories.", "Closing statement: my internship links language infrastructure with inclusive planning.", 15);
    card(slide, 110, 175, 520, 95, "Key takeaway 1", "Building AI infrastructure for Indian languages is fundamentally an inclusion project. Every citizen must have a voice in the digital city.", { accent: C.orange });
    card(slide, 110, 310, 520, 95, "Key takeaway 2", "As AI becomes civic infrastructure, planners require data-curation and governance capabilities.", { accent: C.cyan });
    shape(slide, 110, 460, 520, 112, C.navy, C.navy);
    t(slide, "Closing statement: The product analyst role demands exactly the analytical, spatial, and systems skills that urban planning education develops. Voice tech is the next civic infrastructure.", 135, 488, 470, 55, { size: 17, bold: true, color: C.white, align: "center" });
    city(slide, 760, 210, 420, 180);
    waveform(slide, 760, 365, 430, 145, C.navy);
    t(slide, "Kushagra Tiwari | 2211002141", 800, 585, 360, 24, { size: 18, bold: true, color: C.orange, align: "center" });
  }
}

makeSlides();

const pptx = await PresentationFile.exportPptx(presentation);
await pptx.save(OUT);

try {
  const fs = await import("node:fs/promises");
  await fs.mkdir(PREVIEW_DIR, { recursive: true });
  for (let i = 0; i < presentation.slides.count; i++) {
    const slide = presentation.slides.getItem(i);
    const png = await presentation.export({ slide, format: "png", scale: 1 });
    const path = new URL(`slide-${String(i + 1).padStart(2, "0")}.png`, PREVIEW_DIR);
    await fs.writeFile(path, Buffer.from(await png.arrayBuffer()));
  }
} catch (e) {
  console.error("preview export failed:", e.message);
}

console.log(OUT.pathname);
