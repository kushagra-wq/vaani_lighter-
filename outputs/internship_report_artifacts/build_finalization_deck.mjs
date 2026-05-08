const { Presentation, PresentationFile } = await import("@oai/artifact-tool");

const OUT = new URL("./final/Kushagra_Tiwari_ARTPARK_IISc_Finalization_Sheets_EDITABLE.pptx", import.meta.url);

const presentation = Presentation.create({
  slideSize: { width: 1280, height: 720 },
});

const C = {
  ink: "#172026",
  muted: "#5B6670",
  accent: "#0E6B5A",
  gold: "#C88A2A",
  blue: "#234E70",
  pale: "#E7EFEA",
  light: "#F3F6F3",
  white: "#FFFFFF",
};

const meta = "Name - Kushagra Tiwari    Scholar No. - 2211002141    Sub Code - PLN4201";
const title = "AI-ENABLED DATA QUALITY GOVERNANCE FOR PROJECT VAANI";

function box(slide, x, y, w, h, fill = C.white, line = "#CBD9D2", radius = true) {
  const s = slide.shapes.add({
    geometry: radius ? "roundRect" : "rect",
    position: { left: x, top: y, width: w, height: h },
    fill,
    line: { style: "solid", fill: line, width: 1 },
  });
  return s;
}

function text(slide, value, x, y, w, h, opts = {}) {
  const s = slide.shapes.add({
    geometry: "rect",
    position: { left: x, top: y, width: w, height: h },
    fill: opts.fill || "#FFFFFF00",
    line: { width: 0, fill: "#FFFFFF00" },
  });
  s.text = value;
  s.text.typeface = opts.face || "Aptos";
  s.text.fontSize = opts.size || 18;
  s.text.color = opts.color || C.ink;
  s.text.bold = !!opts.bold;
  s.text.alignment = opts.align || "left";
  s.text.verticalAlignment = opts.valign || "top";
  s.text.insets = { left: 4, right: 4, top: 2, bottom: 2 };
  s.text.autoFit = "shrinkText";
  return s;
}

function card(slide, x, y, w, h, head, body) {
  box(slide, x, y, w, h);
  text(slide, head, x + 14, y + 12, w - 28, 26, { size: 18, bold: true, color: C.accent });
  text(slide, body, x + 14, y + 42, w - 28, h - 50, { size: 13, color: C.ink });
}

function header(slide, sheetNo) {
  slide.background.fill = C.white;
  box(slide, 0, 0, 1280, 38, C.accent, C.accent, false);
  box(slide, 0, 38, 360, 6, C.gold, C.gold, false);
  text(slide, "URBAN INFORMATICS INTERNSHIP FINALIZATION", 24, 8, 480, 24, { size: 16, bold: true, color: C.white });
  text(slide, `${meta}    Sheet No. ${sheetNo}`, 700, 10, 550, 22, { size: 11, color: C.white, align: "right" });
  text(slide, title, 42, 66, 1100, 42, { size: 30, bold: true, color: C.ink });
  text(slide, "Internship finalization sheets | ARTPARK, IISc Bangalore | Bachelor of Planning, MANIT Bhopal", 46, 106, 980, 24, { size: 14, color: C.muted });
}

function pipeline(slide, x, y, w) {
  const labels = ["Delivery", "Schema", "Audio QC", "Manual QC", "ML Risk", "Decision"];
  const gap = 14;
  const bw = (w - gap * 5) / 6;
  labels.forEach((lab, i) => {
    box(slide, x + i * (bw + gap), y, bw, 56, i % 2 ? C.white : C.pale, C.accent);
    text(slide, lab, x + i * (bw + gap), y + 17, bw, 24, { size: 15, bold: true, align: "center", valign: "middle" });
    if (i < 5) {
      const sx = x + i * (bw + gap) + bw + 2;
      box(slide, sx, y + 26, gap - 4, 3, C.gold, C.gold, false);
    }
  });
}

{
  const slide = presentation.slides.add();
  header(slide, 1);
  card(slide, 42, 160, 280, 95, "Internship identity", "Kushagra Tiwari, Bachelor of Planning, worked as Product Analyst Intern at ARTPARK, IISc under Project Vaani from 9 January 2026 to 30 June 2026.");
  card(slide, 342, 160, 280, 95, "Institutional context", "ARTPARK is a deep-tech foundation hosted at IISc, working on AI systems and public-interest technology deployment.");
  card(slide, 642, 160, 280, 95, "Project context", "Project Vaani builds multilingual speech data foundations for Indian languages, including under-represented speech communities.");
  card(slide, 942, 160, 280, 95, "Planning relevance", "Language access is service access. Voice AI can support more inclusive urban and regional digital systems.");
  pipeline(slide, 90, 315, 1100);
  card(slide, 72, 445, 350, 130, "Core thesis proposition", "Multilingual speech datasets should be planned, audited, and governed like public infrastructure because they shape access to digital services.");
  card(slide, 465, 445, 350, 130, "Contribution area", "Vendor monitoring, BhashaSetu UX, Manual QC product design, N8N workflow automation, questionnaire design, and Phase 3 vendor evaluation.");
  card(slide, 858, 445, 350, 130, "AI/ML addition", "WER analytics, audio anomaly detection, risk-weighted sampling, error taxonomy, coverage analytics, and composite QC scoring.");
}

{
  const slide = presentation.slides.add();
  header(slide, 2);
  card(slide, 55, 160, 330, 115, "Problem statement", "India's digital services increasingly depend on voice interfaces, but AI systems underperform when languages, dialects, recording contexts, and districts are under-represented.");
  card(slide, 425, 160, 330, 115, "Operational challenge", "Speech datasets arrive through multiple vendors and require consistent validation across audio, transcript, metadata, language, dialect, and reviewer decisions.");
  card(slide, 795, 160, 385, 115, "Planning challenge", "If language datasets are uneven, public digital systems may reproduce exclusion across regions, classes, literacy levels, and service contexts.");
  ["Vendor", "Reviewer", "Product tool", "ML layer", "Governance"].forEach((lab, i) => {
    box(slide, 105 + i * 220, 330, 108, 70, C.pale, C.accent);
    text(slide, lab, 105 + i * 220, 350, 108, 26, { size: 17, bold: true, align: "center" });
  });
  card(slide, 95, 495, 500, 118, "Research question", "How can AI-assisted quality governance improve the reliability, traceability, and equity of multilingual speech datasets used for public-interest digital systems?");
  card(slide, 655, 495, 500, 118, "Thesis title", "AI-Enabled Data Quality Governance for Inclusive Multilingual Urban Services: Internship Work at ARTPARK, IISc under Project Vaani.");
}

{
  const slide = presentation.slides.add();
  header(slide, 3);
  card(slide, 55, 155, 280, 88, "Methodology 1", "Pipeline observation: map vendor delivery, district-language coverage, file status, and escalation triggers.");
  card(slide, 355, 155, 280, 88, "Methodology 2", "QC design: convert reviewer judgement into structured audio, transcript, metadata, and decision evidence.");
  card(slide, 655, 155, 280, 88, "Methodology 3", "AI/ML layer: apply WER, anomaly flags, active sampling, and composite score logic.");
  card(slide, 955, 155, 280, 88, "Methodology 4", "Governance loop: create vendor feedback, dashboard metrics, rework routing, and final decision trails.");
  box(slide, 80, 310, 1120, 205, C.white, "#CBD9D2");
  text(slide, "Composite QC score", 110, 340, 450, 32, { size: 23, bold: true, color: C.accent });
  text(slide, "QC Score = 0.30 audio quality + 0.25 transcription accuracy + 0.20 metadata compliance + 0.15 language/dialect confidence + 0.10 reviewer consistency", 110, 382, 520, 80, { size: 18, color: C.ink });
  text(slide, "Accept / Rework / Reject", 710, 340, 380, 32, { size: 22, bold: true, color: C.blue });
  text(slide, "The ML layer does not replace reviewers. It prioritises high-risk batches, documents why deeper review is needed, and improves auditability for vendor decisions.", 710, 382, 420, 80, { size: 17 });
  pipeline(slide, 130, 565, 1020);
}

{
  const slide = presentation.slides.add();
  header(slide, 4);
  const entries = [
    ["BhashaSetu UX", "Reviewer interface flows, task navigation, structured error tags, and low-friction audio review."],
    ["Manual QC Product", "Task creation, reviewer allocation, re-review, workload balancing, decision history, and dashboards."],
    ["Questionnaire", "Audio clarity, noise, transcription accuracy, dialect consistency, and metadata completeness."],
    ["N8N Automation", "Partner outreach, vendor onboarding notifications, milestone triggers, and reusable GTM templates."],
    ["Vendor Evaluation", "50-hour sample assessment using WER, audio clarity, language coverage, dialect quality, and schema compliance."],
    ["Challenge Support", "Technical KPI framing for Voice Technology for All Challenge at IISc."],
  ];
  entries.forEach(([h, b], i) => card(slide, 70 + (i % 3) * 390, 165 + Math.floor(i / 3) * 165, 335, 118, h, b));
  text(slide, "What makes this premium", 90, 565, 400, 30, { size: 24, bold: true, color: C.accent });
  text(slide, "The work connects product systems, AI/ML metrics, human review, vendor governance, and planning equity into one coherent thesis-grade narrative.", 90, 603, 1030, 38, { size: 18 });
}

{
  const slide = presentation.slides.add();
  header(slide, 5);
  card(slide, 75, 165, 350, 118, "Outcome 1: Governance", "A clear pipeline for tracking vendor deliveries, evaluating quality, routing rework, and documenting accept/reject decisions.");
  card(slide, 465, 165, 350, 118, "Outcome 2: Product", "A QC product concept and BhashaSetu UX direction that reduces spreadsheet dependency and improves reviewer traceability.");
  card(slide, 855, 165, 350, 118, "Outcome 3: AI/ML", "A credible ML-assisted review framework using WER, anomaly detection, active sampling, and coverage analytics.");
  card(slide, 95, 350, 520, 125, "Learning outcomes", "Large-scale speech dataset operations; workflow automation; UX engineering; KPI design; vendor assessment; AI-assisted QC; and urban informatics framing.");
  card(slide, 665, 350, 520, 125, "Future roadmap", "Deploy dashboards, validate ML risk scoring on reviewed batches, compare vendor scorecards, and extend language-infrastructure research into urban service delivery use cases.");
  box(slide, 120, 565, 1040, 86, C.pale, C.accent);
  text(slide, "Final thesis direction: language infrastructure as urban infrastructure", 140, 585, 1000, 30, { size: 25, bold: true, color: C.ink, align: "center" });
  text(slide, "Project Vaani shows how AI data quality, spatial coverage, and inclusion can become a planning question.", 170, 620, 940, 24, { size: 17, color: C.ink, align: "center" });
}

{
  const slide = presentation.slides.add();
  header(slide, 6);
  text(slide, "URBAN PLANNING <-> AI PRODUCT MANAGEMENT", 60, 150, 760, 34, { size: 28, bold: true, color: C.accent });
  card(slide, 70, 220, 350, 105, "Stakeholder coordination", "Vendor delivery monitoring, reviewer workflow management, escalation tracking, and N8N automation.");
  card(slide, 465, 220, 350, 105, "Survey and evidence methods", "Research-oriented QC questionnaire converts subjective audio review into structured evidence.");
  card(slide, 860, 220, 350, 105, "Spatial representation", "District-language coverage analytics make inclusion gaps visible as planning evidence.");
  card(slide, 70, 380, 350, 105, "Product experimentation", "A/B test baseline spreadsheet review against BhashaSetu structured review and active sampling.");
  card(slide, 465, 380, 350, 105, "Governance metrics", "WER, metadata completeness, reviewer disagreement, turnaround time, and vendor scorecards.");
  card(slide, 860, 380, 350, 105, "Final value proposition", "Relevant, accessible, scalable, and auditable AI data governance for inclusive Digital India.");
  box(slide, 130, 570, 1020, 80, C.pale, C.accent);
  text(slide, "Reference-informed synthesis: AI infrastructure = planning infrastructure in the digital age", 150, 590, 980, 26, { size: 22, bold: true, align: "center" });
  text(slide, "This sheet adapts the reference deck's product-management framing to Kushagra's Project Vaani internship work.", 190, 622, 900, 22, { size: 15, align: "center" });
}

{
  const slide = presentation.slides.add();
  header(slide, 7);
  text(slide, "HUMANISED VIVA EXPLANATION", 60, 150, 760, 34, { size: 28, bold: true, color: C.accent });
  card(slide, 70, 215, 520, 110, "Two-minute explanation", "I worked on the QC and product layer of Project Vaani: vendor batches, reviewer tasks, BhashaSetu UX, N8N automation, and AI/ML quality signals.");
  card(slide, 650, 215, 520, 110, "What I will not overclaim", "I will not say I trained the full speech model. My contribution is product analysis, QC governance, automation thinking, and AI decision-support design.");
  card(slide, 70, 390, 350, 110, "Planning angle", "Language access is public-service access. Voice systems must understand local speech to support inclusive urban services.");
  card(slide, 465, 390, 350, 110, "AI/ML angle", "WER, CER, audio flags, metadata checks, and risk scoring help prioritise human review.");
  card(slide, 860, 390, 350, 110, "Product angle", "BhashaSetu can turn repeated reviewer work into structured, faster, traceable QC decisions.");
  box(slide, 140, 585, 1000, 70, C.pale, C.accent);
  text(slide, "One-line defence: AI supports review; humans remain accountable.", 170, 603, 940, 26, { size: 23, bold: true, align: "center" });
  text(slide, "This keeps the work genuine, technically credible, and easy to explain.", 200, 632, 880, 20, { size: 15, align: "center" });
}

{
  const slide = presentation.slides.add();
  header(slide, 8);
  text(slide, "DASHBOARD MOCKUP + RISK-SCORING CODE", 60, 150, 850, 34, { size: 28, bold: true, color: C.accent });
  box(slide, 70, 210, 520, 285, C.white, "#CBD9D2");
  box(slide, 70, 210, 520, 35, C.accent, C.accent, false);
  text(slide, "Project Vaani QC Dashboard", 90, 220, 430, 22, { size: 17, bold: true, color: C.white });
  [["Batches", "128"], ["High risk", "19"], ["Accepted", "74%"], ["Rework", "16%"]].forEach(([label, value], i) => {
    box(slide, 95 + i * 118, 270, 95, 48, i % 2 ? "#F7E9D3" : C.pale, "#D6E1DC");
    text(slide, label, 105 + i * 118, 278, 80, 16, { size: 10, color: C.muted });
    text(slide, value, 105 + i * 118, 294, 80, 22, { size: 22, bold: true });
  });
  box(slide, 95, 360, 200, 105, "#F8FAF9", "#D6E1DC");
  box(slide, 330, 360, 220, 105, "#F8FAF9", "#D6E1DC");
  text(slide, "Coverage Heatmap", 110, 374, 160, 18, { size: 13, bold: true, color: C.accent });
  text(slide, "Reviewer Queue", 345, 374, 160, 18, { size: 13, bold: true, color: C.accent });
  ["Kannada | High | Senior", "Hindi | Medium | Review", "Marathi | Low | Audit"].forEach((line, i) => text(slide, line, 345, 405 + i * 24, 180, 18, { size: 11 }));
  box(slide, 650, 210, 520, 285, "#111827", "#334155");
  [
    "for batch in vendor_submissions:",
    "    audio = noise + silence + clipping",
    "    text = normalize(WER) + normalize(CER)",
    "    meta = missing_fields / required_fields",
    "    risk = 0.30*audio + 0.25*text",
    "    risk += 0.20*meta + 0.15*coverage_gap",
    "    risk += 0.10*vendor_history",
    "    if risk > 0.70: senior_review()",
    "    elif risk > 0.40: normal_review()",
    "    else: random_audit()",
  ].forEach((line, i) => text(slide, line, 675, 235 + i * 23, 460, 18, { size: 14, color: "#D1FAE5", face: "Courier New" }));
  card(slide, 130, 560, 1020, 75, "How to explain this sheet", "The dashboard picture shows what the team needs to see. The code block shows how AI/ML signals become a simple review-priority decision. This makes the contribution visual, technical, and explainable.");
}

const pptx = await PresentationFile.exportPptx(presentation);
await pptx.save(OUT);
console.log(OUT.pathname);
