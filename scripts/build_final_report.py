import re
from pathlib import Path
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

ROOT = Path(__file__).resolve().parents[1]
SEC_DIR = ROOT / "reports" / "sections"
OUT_DOCX = ROOT / "reports" / "final_report.docx"
OUT_PDF = ROOT / "reports" / "final_report.pdf"

META = {
    "title": "Canadian Aviation Operational Risk Intelligence: Patterns, Accident-Status Classification, and Unusual Reporting Levels in Transport Canada's CADORS",
    "running_head": "CANADIAN AVIATION RISK INTELLIGENCE (CADORS)",
    "authors": "Bibash (BIbash09), Bishal Dahal, Milan (Milan2170), and Atish (Atish997) — Group 5",
    "affiliation": "Master of Data Analytics, University of Niagara Falls Canada",
    "course": "DAMO 699: Data Analytics Capstone",
    "date": "November 29, 2026",
}

ABSTRACT_TEXT = (
    "Transport Canada's Civil Aviation Daily Occurrence Reporting System (CADORS) captures preliminary "
    "civil aviation occurrence reports across Canada, yet its multi-table structure, multi-label categories, "
    "and absence of flight-movement denominators complicate operational analysis. Using a checksum-verified "
    "snapshot downloaded on October 15, 2026 (407,168 total reports; 394,191 across complete calendar years "
    "1993–2025, with 2.53% recorded as accidents), this capstone develops a reproducible PostgreSQL and Python "
    "workflow addressing three research questions (RQ1–RQ3) alongside a four-page Power BI dashboard. For RQ1, "
    "exploratory aggregation shows annual reporting grew from 3,083 in 1993 to 23,383 in 2025 with a mid-year "
    "peak, while a Negative Binomial fixed-effects model on 2001–2025 Canadian aerodrome-month Bird counts "
    "(59,319 rows; dispersion parameter 1.0693) confirms strong seasonality (LR chi-square = 5,610.67, p < .001), "
    "peaking in August at 14.09 times January levels (95% CI [12.32, 16.12]). For RQ2, chronological logistic "
    "regression on pre-outcome features (2001–2025) achieves a 2022–2025 test PR-AUC of 0.276 versus 0.016 "
    "for a dummy baseline (F1 = 0.303). For RQ3, rolling count models with 99% prediction limits maintain "
    "98.71% coverage across 2022–2025 and generate 26.4 alerts per month compared with 159.2 under a three-year "
    "seasonal benchmark, providing analysts an interpretable triage workflow."
)

REFERENCES_APA = [
    "International Civil Aviation Organization. (2018). *Safety management manual* (4th ed., Doc 9859). https://icao.int",
    "Reid, S. (2021, July 15). The Civil Aviation Daily Occurrence Reporting System (CADORS). *Aviation Safety Letter*, Issue 2/2021. Transport Canada. https://canada.ca",
    "Schröer, C., Kruse, F., & Marx Gómez, J. (2021). A systematic literature review on applying CRISP-DM process model. *Procedia Computer Science, 181*, 526–534. https://doi.org",
    "Transport Canada. (2025). *Civil Aviation Daily Occurrence Reporting System (CADORS) manual* (5th ed., TP 4044). https://canada.ca",
    "Transport Canada. (2026). *Civil Aviation Daily Occurrence Report System* [Data set]. Government of Canada Open Government Portal. Retrieved October 15, 2026, from https://canada.ca",
]

def normalize_terms(text):
    text = text.replace("Aircraft Incident", "AIRCRAFT_INCIDENT_TITLE")
    text = text.replace("Aviation Incident", "AVIATION_INCIDENT_TITLE")
    text = re.sub(r"\bairports\b", "aerodromes", text)
    text = re.sub(r"\bAirport\b", "Aerodrome", text)
    text = re.sub(r"\bairport\b", "aerodrome", text)
    text = re.sub(r"\bincidents\b", "non-accident reports", text)
    text = re.sub(r"\bIncident\b", "Non-accident report", text)
    text = re.sub(r"\bincident\b", "non-accident report", text)
    text = text.replace("AIRCRAFT_INCIDENT_TITLE", "Aircraft Incident")
    text = text.replace("AVIATION_INCIDENT_TITLE", "Aviation Incident")
    return text

def strip_refs(text):
    return re.split(r"\n## References\b", text)[0].strip()

def prepare_sections():
    files = sorted(SEC_DIR.glob("0[1-9]_*.md"))
    raw = {f.name: strip_refs(f.read_text(encoding="utf-8")) for f in files}

    # Section 01: Table 1
    s1 = raw["01_introduction.md"]
    s1 = s1.replace("| Research question | Method | Section |", "**Table 1**\n*Summary of Research Questions, Analytical Methods, and Report Sections*\n\n| Research question | Method | Section |", 1)
    s1 = s1.replace("three research questions:", "three research questions (Table 1):")
    raw["01_introduction.md"] = s1

    # Section 02: Table 2.1..2.5 -> Table 2..6, Figure 2.1 -> Figure 1
    s2 = raw["02_data_preparation.md"]
    for old, new in [("Table 2.1", "Table 2"), ("Table 2.2", "Table 3"), ("Table 2.3", "Table 4"),
                     ("Table 2.4", "Table 5"), ("Table 2.5", "Table 6"), ("Figure 2.1", "Figure 1")]:
        s2 = s2.replace(old, new)
    raw["02_data_preparation.md"] = s2

    # Section 03: Add H1, Table 3.1..3.2 -> Table 7..8, Figure 1..8 -> Figure 2..9, embed all 8 images
    s3 = "# 3. RQ1: Reporting Patterns and Bird Seasonality\n\n" + raw["03_rq1_patterns_and_seasonality.md"]
    s3 = re.split(r"\n## Figures and Source Artifacts Referenced\b", s3)[0].strip()
    s3 = re.sub(r"\*Table 3\.1:[^*\n]+\*", "**Table 7**\n*Summary of CADORS Reporting Volume and Accident-Classified Share Across Reporting Periods (1993–2025)*", s3)
    s3 = re.sub(r"\*Table 3\.2:[^*\n]+\*", "**Table 8**\n*Estimated Monthly Ratios of Expected Bird Reports Relative to January (2001–2025)*", s3)
    s3 = s3.replace("Table 3.1", "Table 7").replace("Table 3.2", "Table 8")
    for i in range(8, 0, -1):
        s3 = re.sub(rf"\bFigure {i}\b", f"Figure {i+1}", s3)
    s3 = re.sub(r"\s*\(`reports/figures/[^`]+`\)", "", s3)
    s3 = re.sub(r"`reports/figures/[^`]+`;\s*", "", s3)
    fig_embeds_s3 = [
        ("four reporting periods:", "\n\n**Figure 2**\n*Annual CADORS Reports and Accident Share (1993–2025, with 2026 Marked Partial)*\n![Annual CADORS reports and accident share](../figures/rq1a_yearly_reports.png)\n\n**Figure 3**\n*Monthly CADORS Report Volume Over Time (1993–2025)*\n![Monthly CADORS report volume](../figures/rq1a_monthly_series.png)"),
        ("February total.", "\n\n**Figure 4**\n*Aggregate Calendar-Month Reporting Profile (1993–2025)*\n![Calendar-month reporting profile](../figures/rq1a_calendar_month.png)"),
        ("`3.03%`).", "\n\n**Figure 5**\n*Reports by Transport Canada Region and Top 15 Aerodromes (1993–2025)*\n![Reports by region and aerodrome](../figures/rq1a_geography_aerodromes.png)"),
        ("`5.67%`).", "\n\n**Figure 6**\n*Annual Report Share of the Top 15 CADORS Category Labels (1993–2025)*\n![Top 15 CADORS category labels](../figures/rq1a_top15_categories.png)"),
        ("\\text{Lift} > 1.0$):", "\n\n**Figure 7**\n*High-Lift Pairwise Occurrence Category Co-Occurrences (1993–2025)*\n![Category pairs lift](../figures/rq1a_category_pairs_lift.png)"),
        ("10^{-300}$).", "\n\n**Figure 8**\n*Estimated Monthly Ratios of Expected Bird Reports Relative to January (2001–2025)*\n![RQ1b month effects](../figures/rq1b_month_effects.png)"),
        ("major hubs.", "\n\n**Figure 9**\n*Residual Diagnostics for the RQ1b Negative Binomial Seasonality Model*\n![RQ1b residual diagnostics](../figures/rq1b_residual_diagnostics.png)"),
    ]
    for anchor, block in fig_embeds_s3:
        assert anchor in s3, f"Missing anchor: {anchor}"
        s3 = s3.replace(anchor, anchor + block, 1)
    raw["03_rq1_patterns_and_seasonality.md"] = s3

    # Section 04: Table 9..12, Figure 10..11
    s4 = raw["04_rq2_classification.md"]
    s4 = s4.replace("| Dataset | Years | Purpose |", "**Table 9**\n*Chronological Split of CADORS Study Population for RQ2 (2001–2025)*\n\n| Dataset | Years | Purpose |", 1)
    s4 = s4.replace("| Dataset | Number of reports |", "**Table 10**\n*Report Counts and Accident Shares Across RQ2 Splits*\n\n| Dataset | Number of reports |", 1)
    s4 = s4.replace("| Evaluation metric | Dummy baseline |", "**Table 11**\n*RQ2 Test-Set Classification Performance (2022–2025)*\n\n| Evaluation metric | Dummy baseline |", 1)
    s4 = s4.replace("| | Predicted accident |", "**Table 12**\n*RQ2 Test-Set Confusion Matrix at Validation-Selected Threshold (2022–2025)*\n\n| | Predicted accident |", 1)
    s4 = s4.replace("![Precision–recall curve, test years 2022–2025](../figures/rq2_pr_curve.png)",
                    "**Figure 10**\n*Precision–Recall Curve for RQ2 Accident-Status Classification (Test Years 2022–2025)*\n![Precision–recall curve](../figures/rq2_pr_curve.png)")
    s4 = s4.replace("![Calibration, test years 2022–2025](../figures/rq2_calibration.png)",
                    "**Figure 11**\n*Probability Calibration Curve for RQ2 Logistic Regression (Test Years 2022–2025)*\n![Calibration curve](../figures/rq2_calibration.png)")
    s4 = s4.replace("into three chronological parts:", "into three chronological parts (Table 9 and Table 10):")
    s4 = s4.replace("on the 2022–2025 test set:", "on the 2022–2025 test set (Table 11, Table 12, Figure 10, and Figure 11):")
    raw["04_rq2_classification.md"] = s4

    # Section 05: Table 5.1..5.5 -> Table 13..17, Figure 5.1..5.3 -> Figure 12..14
    s5 = raw["05_rq3_monitoring.md"]
    for old, new in [("Table 5.1", "Table 13"), ("Table 5.2", "Table 14"), ("Table 5.3", "Table 15"),
                     ("Table 5.4", "Table 16"), ("Table 5.5", "Table 17"),
                     ("Figure 5.1", "Figure 12"), ("Figure 5.2", "Figure 13"), ("Figure 5.3", "Figure 14")]:
        s5 = s5.replace(old, new)
    raw["05_rq3_monitoring.md"] = s5

    # Section 06: Table 18
    s6 = raw["06_evaluation_and_limitations.md"]
    s6 = s6.replace("| Research question | Method |", "**Table 18**\n*Summary of Analytical Methods, Evaluation Criteria, and Uncertainty Metrics Across RQ1–RQ3*\n\n| Research question | Method |", 1)
    s6 = s6.replace("evaluated against predefined criteria:", "evaluated against predefined criteria (Table 18):")
    raw["06_evaluation_and_limitations.md"] = s6

    # Section 07: Figure 15..18
    s7 = raw["07_dashboard.md"]
    dash_figs = [
        ("**Page 2.", "**Figure 15**\n*Power BI Dashboard Page 1: CADORS Executive Overview (1993–2025)*\n![Power BI Page 1 Overview](../../powerbi/page1_overview.jpeg)\n\n**Page 2."),
        ("**Page 3.", "**Figure 16**\n*Power BI Dashboard Page 2: Occurrence Categories and Seasonality*\n![Power BI Page 2 Categories](../../powerbi/page2_categories.jpeg)\n\n**Page 3."),
        ("**Page 4.", "**Figure 17**\n*Power BI Dashboard Page 3: Aerodrome–Category Months Flagged for Review (RQ3)*\n![Power BI Page 3 Aerodrome Months](../../powerbi/page3_airport_months.jpeg)\n\n**Page 4."),
        ("## 7.4 Checks", "**Figure 18**\n*Power BI Dashboard Page 4: Data Quality, Completeness, and Snapshot Reconciliation*\n![Power BI Page 4 Data Quality](../../powerbi/page4_data_quality.jpeg)\n\n## 7.4 Checks"),
    ]
    for anchor, repl in dash_figs:
        s7 = s7.replace(anchor, repl, 1)
    s7 = s7.replace("four Power BI pages,", "four Power BI pages (Figures 15–18),")
    raw["07_dashboard.md"] = s7

    # Section 08: Table 19
    s8 = raw["08_project_lifecycle.md"]
    s8 = s8.replace("| Date | Decision | Reason |", "**Table 19**\n*Key Analytical and Data Governance Decisions Recorded in the Project Decision Log*\n\n| Date | Decision | Reason |", 1)
    s8 = s8.replace("recorded in `agile/decision_log.md`:", "recorded in `agile/decision_log.md` (Table 19):")
    raw["08_project_lifecycle.md"] = s8

    return "\n\n---\n\n".join(normalize_terms(raw[f.name]) for f in files)

def set_apa_table_borders(table):
    tblPr = table._tbl.tblPr
    tblPr.append(parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="8" w:space="0" w:color="000000"/>'
        '<w:bottom w:val="single" w:sz="8" w:space="0" w:color="000000"/>'
        '<w:insideH w:val="none"/><w:left w:val="none"/><w:right w:val="none"/><w:insideV w:val="none"/>'
        '</w:tblBorders>'
    ))
    if len(table.rows) > 0:
        for cell in table.rows[0].cells:
            cell._tc.get_or_add_tcPr().append(parse_xml(
                f'<w:tcBorders {nsdecls("w")}><w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/></w:tcBorders>'
            ))

def add_page_number_header(section):
    p = section.header.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r1 = p.add_run(META["running_head"] + "\t\t")
    r1.font.name = "Times New Roman"; r1.font.size = Pt(12)
    r_pg = p.add_run(); r_pg.font.name = "Times New Roman"; r_pg.font.size = Pt(12)
    for el in [
        parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w')),
        parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls('w')),
        parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w')),
        parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w')),
    ]:
        r_pg._r.append(el)

def add_formatted_runs(p, text, base_italic=False):
    text = re.sub(r"\$([^$]+)\$", r"\1", text)
    for tok in re.split(r"(\*\*.*?\*\*|\*[^*]+\*|`[^`]+`)", text):
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**"):
            r = p.add_run(tok[2:-2]); r.bold = True; r.italic = base_italic
        elif tok.startswith("*") and tok.endswith("*"):
            r = p.add_run(tok[1:-1]); r.italic = True
        elif tok.startswith("`") and tok.endswith("`"):
            r = p.add_run(tok[1:-1]); r.italic = base_italic
        else:
            r = p.add_run(tok); r.italic = base_italic
        r.font.name = "Times New Roman"; r.font.size = Pt(12)

def build_docx(assembled_md):
    doc = Document()
    sec = doc.sections[0]
    sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Inches(1.0)
    add_page_number_header(sec)

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"; normal.font.size = Pt(12)
    normal.paragraph_format.line_spacing = 2.0; normal.paragraph_format.space_after = Pt(0)

    for _ in range(3):
        doc.add_paragraph()
    p_title = doc.add_paragraph(); p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p_title.add_run(META["title"]); r.bold = True; r.font.size = Pt(14)
    doc.add_paragraph()
    for line in [META["authors"], META["affiliation"], META["course"], META["date"]]:
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.add_run(line)
    doc.add_page_break()

    p_abs_h = doc.add_paragraph(); p_abs_h.alignment = WD_ALIGN_PARAGRAPH.CENTER; p_abs_h.add_run("Abstract").bold = True
    p_abs = doc.add_paragraph(ABSTRACT_TEXT); p_abs.paragraph_format.first_line_indent = Inches(0)
    doc.add_page_break()

    p_toc_h = doc.add_paragraph(); p_toc_h.alignment = WD_ALIGN_PARAGRAPH.CENTER; p_toc_h.add_run("Table of Contents").bold = True
    p_toc = doc.add_paragraph(); p_toc.paragraph_format.line_spacing = 1.15
    r_toc = p_toc.add_run()
    for el in [
        parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w')),
        parse_xml(r'<w:instrText %s xml:space="preserve"> TOC \o "1-2" \h \z \u </w:instrText>' % nsdecls('w')),
        parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w')),
        parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w')),
    ]:
        r_toc._r.append(el)
    doc.add_page_break()

    lines = assembled_md.splitlines()
    i, first_h1 = 0, True
    while i < len(lines):
        line = lines[i].strip()
        if not line or line == "---":
            i += 1; continue
        if line.startswith("# "):
            if not first_h1:
                doc.add_page_break()
            first_h1 = False
            h = doc.add_heading(line[2:].strip(), level=1); h.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in h.runs:
                r.font.name = "Times New Roman"; r.font.size = Pt(12); r.bold = True; r.font.color.rgb = RGBColor(0, 0, 0)
            i += 1; continue
        if line.startswith("## "):
            h = doc.add_heading(line[3:].strip(), level=2)
            for r in h.runs:
                r.font.name = "Times New Roman"; r.font.size = Pt(12); r.bold = True; r.font.color.rgb = RGBColor(0, 0, 0)
            i += 1; continue
        if line.startswith("### "):
            h = doc.add_heading(line[4:].strip(), level=3)
            for r in h.runs:
                r.font.name = "Times New Roman"; r.font.size = Pt(12); r.bold = True; r.italic = True; r.font.color.rgb = RGBColor(0, 0, 0)
            i += 1; continue
        if line.startswith("|"):
            tbl_lines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                tbl_lines.append(lines[i].strip()); i += 1
            rows = [r for r in tbl_lines if not re.match(r"^\|[\s\-:|]+\|$", r)]
            if rows:
                parsed = [[c.strip() for c in r.strip("|").split("|")] for r in rows]
                ncols = max(len(r) for r in parsed)
                t = doc.add_table(rows=len(parsed), cols=ncols); t.alignment = WD_TABLE_ALIGNMENT.CENTER
                for r_idx, r_vals in enumerate(parsed):
                    for c_idx in range(ncols):
                        p = t.cell(r_idx, c_idx).paragraphs[0]
                        p.paragraph_format.line_spacing = 1.15; p.paragraph_format.space_before = Pt(2); p.paragraph_format.space_after = Pt(2)
                        add_formatted_runs(p, r_vals[c_idx] if c_idx < len(r_vals) else "")
                        for run in p.runs:
                            run.font.size = Pt(10)
                            if r_idx == 0:
                                run.bold = True
                set_apa_table_borders(t); doc.add_paragraph()
            continue
        m_img = re.search(r"!\[(.*?)\]\((.*?)\)", line)
        if m_img:
            img_path = (SEC_DIR / m_img.group(2)).resolve()
            if img_path.exists():
                p_img = doc.add_paragraph(); p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER; p_img.paragraph_format.line_spacing = 1.15
                p_img.add_run().add_picture(str(img_path), width=Inches(6.0))
            i += 1; continue
        if re.match(r"^(\* |- |\d+\. )", line):
            p = doc.add_paragraph(style="List Bullet"); p.paragraph_format.line_spacing = 1.5
            add_formatted_runs(p, re.sub(r"^(\* |- |\d+\. )", "", line))
            i += 1; continue
        p = doc.add_paragraph()
        if re.match(r"^\*\*(Table|Figure) \d+\*\*$", line) or (re.match(r"^\*[^*]+\*$", line) and i > 0 and re.match(r"^\*\*(Table|Figure) \d+\*\*$", lines[i-1].strip())):
            p.paragraph_format.line_spacing = 1.15; p.paragraph_format.keep_with_next = True
        else:
            p.paragraph_format.first_line_indent = Inches(0.5)
        add_formatted_runs(p, line)
        i += 1

    doc.add_page_break()
    p_ref_h = doc.add_paragraph(); p_ref_h.alignment = WD_ALIGN_PARAGRAPH.CENTER; p_ref_h.add_run("References").bold = True
    for ref in sorted(REFERENCES_APA):
        p = doc.add_paragraph(); p.paragraph_format.left_indent = Inches(0.5); p.paragraph_format.first_line_indent = Inches(-0.5); p.paragraph_format.line_spacing = 2.0
        add_formatted_runs(p, ref)

    doc.save(str(OUT_DOCX))

if __name__ == "__main__":
    import win32com.client
    md = prepare_sections()
    build_docx(md)
    word = win32com.client.DispatchEx("Word.Application")
    word.Visible = False
    wdoc = word.Documents.Open(str(OUT_DOCX.resolve()))
    wdoc.Fields.Update()
    for toc in wdoc.TablesOfContents:
        toc.Update()
    wdoc.Save()
    wdoc.ExportAsFixedFormat(str(OUT_PDF.resolve()), 17)
    wdoc.Close(False)
    word.Quit()
    print("Built DOCX and PDF with updated TOC!")
