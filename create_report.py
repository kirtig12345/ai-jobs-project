from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image,
    PageBreak, Table, TableStyle
)

project = Path.home() / "ai_jobs_project"
charts = project / "charts"
report_dir = project / "report"
report_dir.mkdir(exist_ok=True)

output_pdf = report_dir / "AI_Jobs_Salary_Final_Report.pdf"

doc = SimpleDocTemplate(
    str(output_pdf),
    pagesize=A4,
    rightMargin=45,
    leftMargin=45,
    topMargin=45,
    bottomMargin=45
)

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="CoverTitle",
    parent=styles["Title"],
    fontSize=24,
    leading=30,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#17365D"),
    spaceAfter=18
))
styles.add(ParagraphStyle(
    name="SectionHeading",
    parent=styles["Heading1"],
    fontSize=17,
    leading=22,
    textColor=colors.HexColor("#17365D"),
    spaceBefore=12,
    spaceAfter=10
))
styles.add(ParagraphStyle(
    name="ChartCaption",
    parent=styles["Normal"],
    fontSize=10,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#444444"),
    spaceAfter=12
))

story = []

# Cover page
story.append(Spacer(1, 1.2 * inch))
story.append(Paragraph(
    "AI Impact on Jobs and Salaries",
    styles["CoverTitle"]
))
story.append(Paragraph(
    "Data Warehouse and ETL Analytics Project",
    styles["Heading2"]
))
story.append(Spacer(1, 0.3 * inch))
story.append(Paragraph(
    "Study period: 2020–2026 project scope",
    styles["Heading2"]
))
story.append(Paragraph(
    "Dataset coverage: 2020–2025",
    styles["Heading2"]
))
story.append(Spacer(1, 0.4 * inch))
story.append(Paragraph(
    "This project analyzes job and salary records using Python, "
    "Pandas, PostgreSQL, SQL queries, and data visualizations.",
    styles["BodyText"]
))
story.append(PageBreak())

# Introduction
story.append(Paragraph("1. Introduction", styles["SectionHeading"]))
story.append(Paragraph(
    "The purpose of this project is to explore salary patterns across "
    "job titles, experience levels, employment types, work modes, and "
    "years. The analysis uses a dataset containing 71,913 records. "
    "Although the project title refers to 2020–2026, the available "
    "records in this analysis cover 2020–2025.",
    styles["BodyText"]
))
story.append(Spacer(1, 12))

# Objectives
story.append(Paragraph("2. Project Objectives", styles["SectionHeading"]))
objectives = [
    "Clean and prepare the dataset for analysis.",
    "Build a dimensional data warehouse in PostgreSQL.",
    "Use SQL to analyze salary patterns and job categories.",
    "Create charts to communicate key findings.",
]
for item in objectives:
    story.append(Paragraph("• " + item, styles["BodyText"]))
    story.append(Spacer(1, 5))

# Dataset
story.append(Paragraph("3. Dataset Overview", styles["SectionHeading"]))
story.append(Paragraph(
    "The dataset contains 71,913 records and includes fields such as "
    "work year, experience level, employment type, job title, salary, "
    "salary currency, salary in USD, employee residence, remote ratio, "
    "company location, company size, work mode, role family, and an "
    "ISCO group hint. The ISCO group hint contains missing values in "
    "the source data; these should be handled according to the project's "
    "documented cleaning rules.",
    styles["BodyText"]
))
story.append(Spacer(1, 12))

# ETL
story.append(Paragraph("4. ETL Process", styles["SectionHeading"]))
story.append(Paragraph(
    "<b>Extract:</b> Load the source dataset into Python using Pandas.",
    styles["BodyText"]
))
story.append(Spacer(1, 5))
story.append(Paragraph(
    "<b>Transform:</b> Inspect data quality, clean and standardize fields, "
    "and prepare dimension and fact data.",
    styles["BodyText"]
))
story.append(Spacer(1, 5))
story.append(Paragraph(
    "<b>Load:</b> Load the prepared data into PostgreSQL tables for "
    "warehouse storage and SQL analysis.",
    styles["BodyText"]
))
story.append(Spacer(1, 12))

# Data warehouse
story.append(Paragraph("5. Data Warehouse Design", styles["SectionHeading"]))
story.append(Paragraph(
    "The warehouse uses a star-schema design with one fact table and "
    "six dimension tables. The fact table, fact_job_salary, stores job "
    "and salary records. The dimensions describe job, company, experience, "
    "employment, location, and time. Foreign-key matching checks were "
    "performed to validate relationships between the fact and dimension "
    "tables.",
    styles["BodyText"]
))
story.append(Spacer(1, 12))

# Analysis findings
story.append(Paragraph("6. SQL Analysis and Key Findings", styles["SectionHeading"]))

findings = [
    ["Analysis", "Finding"],
    ["Salary by year",
     "Average salary rose from about $102,251 in 2020 to about $152,296 in 2024. "
     "The 2025 average was about $151,438."],
    ["Experience level",
     "Executive-level records had the highest average salary, about $202,080. "
     "Entry-level records averaged about $98,017."],
    ["Employment type",
     "Full-time records averaged about $151,786. Contract records averaged "
     "about $104,233; smaller categories should be interpreted cautiously."],
    ["Work mode",
     "On-site records averaged about $152,147 and remote records about "
     "$149,410. Hybrid records had fewer observations."],
    ["Role family",
     "AI Architect records averaged about $212,068, while Data Analyst "
     "records averaged about $108,602 among the analyzed role categories."],
]

table = Table(findings, colWidths=[1.35 * inch, 4.9 * inch], repeatRows=1)
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17365D")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("FONTSIZE", (0, 0), (-1, -1), 8),
    ("LEADING", (0, 0), (-1, -1), 10),
    ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ("TOPPADDING", (0, 0), (-1, -1), 6),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
]))
story.append(table)
story.append(Spacer(1, 12))

story.append(Paragraph(
    "These are descriptive comparisons, not proof that AI caused salary "
    "differences. Sample sizes vary across categories, and the results "
    "should be interpreted in the context of the available dataset.",
    styles["BodyText"]
))
story.append(PageBreak())

# Charts
story.append(Paragraph("7. Data Visualizations", styles["SectionHeading"]))

chart_info = [
    ("salary_by_year.png", "Figure 1. Average salary by year"),
    ("salary_by_experience.png", "Figure 2. Average salary by experience level"),
    ("salary_by_employment.png", "Figure 3. Average salary by employment type"),
    ("salary_by_work_mode.png", "Figure 4. Average salary by work mode"),
    ("salary_by_role_family.png", "Figure 5. Average salary by role family"),
]

for filename, caption in chart_info:
    chart_path = charts / filename
    if chart_path.exists():
        img = Image(str(chart_path))
        img._restrictSize(6.3 * inch, 3.7 * inch)
        story.append(img)
        story.append(Paragraph(caption, styles["ChartCaption"]))
        story.append(Spacer(1, 8))
    else:
        story.append(Paragraph(
            "Chart file not found: " + filename,
            styles["BodyText"]
        ))
        story.append(Spacer(1, 8))

# Conclusion
story.append(Paragraph("8. Conclusion", styles["SectionHeading"]))
story.append(Paragraph(
    "This project demonstrates a complete analytics workflow, from data "
    "preparation through dimensional data warehousing, SQL analysis, and "
    "visualization. The results show differences in average salary by "
    "year, experience, employment type, work mode, and role family. "
    "Further analysis with additional data and appropriate statistical "
    "methods would be needed to establish causal effects of AI on jobs "
    "and salaries.",
    styles["BodyText"]
))
story.append(Spacer(1, 12))

story.append(Paragraph("9. Tools Used", styles["SectionHeading"]))
story.append(Paragraph(
    "Python, Pandas, Matplotlib, PostgreSQL, SQL, and ReportLab.",
    styles["BodyText"]
))

def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 9)
    canvas.drawCentredString(
        A4[0] / 2, 25, f"Page {doc.page}"
    )
    canvas.restoreState()

doc.build(
    story,
    onFirstPage=add_page_number,
    onLaterPages=add_page_number
)

print(f"\nFinal report created: {output_pdf}")
