from __future__ import annotations

import re
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import Image, PageBreak, Paragraph, SimpleDocTemplate, Spacer


BASE_DIR = Path(__file__).resolve().parent
MARKDOWN_PATH = BASE_DIR / "REPORT.md"
PDF_PATH = BASE_DIR / "REPORT.pdf"
FALLBACK_PDF_PATH = BASE_DIR / "REPORT_polished.pdf"
IMAGE_PATTERN = re.compile(r"!\[(?P<caption>.*?)\]\((?P<path>.*?)\)")


def build_styles():
    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="Cover",
            parent=styles["Title"],
            fontName="Helvetica-Bold",
            fontSize=22,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#243239"),
            spaceAfter=14,
        )
    )
    styles.add(
        ParagraphStyle(
            name="SubCover",
            parent=styles["Normal"],
            fontName="Helvetica",
            fontSize=11,
            alignment=TA_CENTER,
            leading=16,
            textColor=colors.HexColor("#4d5960"),
        )
    )
    styles.add(
        ParagraphStyle(
            name="Body",
            parent=styles["Normal"],
            fontName="Helvetica",
            fontSize=10.5,
            leading=15,
            spaceAfter=6,
        )
    )
    styles.add(
        ParagraphStyle(
            name="HeadingOneCustom",
            parent=styles["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=17,
            leading=21,
            textColor=colors.HexColor("#8e4224"),
            spaceBefore=10,
            spaceAfter=8,
        )
    )
    styles.add(
        ParagraphStyle(
            name="HeadingTwoCustom",
            parent=styles["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=13,
            leading=16,
            textColor=colors.HexColor("#243239"),
            spaceBefore=8,
            spaceAfter=6,
        )
    )
    styles.add(
        ParagraphStyle(
            name="HeadingThreeCustom",
            parent=styles["Heading3"],
            fontName="Helvetica-Bold",
            fontSize=11.5,
            leading=15,
            textColor=colors.HexColor("#243239"),
            spaceBefore=6,
            spaceAfter=5,
        )
    )
    styles.add(
        ParagraphStyle(
            name="BulletCustom",
            parent=styles["Normal"],
            fontName="Helvetica",
            fontSize=10.5,
            leading=14.5,
            leftIndent=14,
            bulletIndent=4,
            spaceAfter=3,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Caption",
            parent=styles["Normal"],
            fontName="Helvetica-Oblique",
            fontSize=9.5,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#4d5960"),
            spaceAfter=10,
        )
    )
    return styles


def sanitize_text(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace("**", "")
        .replace("`", "")
    )


def add_image(story: list, styles, image_path: Path, caption: str) -> None:
    image = Image(str(image_path))
    max_width = 16.5 * cm
    max_height = 11.5 * cm
    width = image.imageWidth
    height = image.imageHeight
    scale = min(max_width / width, max_height / height)
    image.drawWidth = width * scale
    image.drawHeight = height * scale
    story.append(Spacer(1, 0.15 * cm))
    story.append(image)
    story.append(Paragraph(sanitize_text(caption), styles["Caption"]))


def build_story():
    styles = build_styles()
    story = []
    lines = MARKDOWN_PATH.read_text(encoding="utf-8").splitlines()
    cover_mode = True

    for line in lines:
        stripped = line.strip()

        if not stripped:
            story.append(Spacer(1, 0.14 * cm))
            continue

        if stripped == "---":
            cover_mode = False
            story.append(PageBreak())
            continue

        if stripped == r"\pagebreak":
            story.append(PageBreak())
            continue

        image_match = IMAGE_PATTERN.fullmatch(stripped)
        if image_match:
            image_path = (BASE_DIR / image_match.group("path")).resolve()
            add_image(story, styles, image_path, image_match.group("caption"))
            continue

        if cover_mode:
            if stripped.startswith("# "):
                story.append(Spacer(1, 4.2 * cm))
                story.append(Paragraph(sanitize_text(stripped[2:]), styles["Cover"]))
            else:
                story.append(Paragraph(sanitize_text(stripped), styles["SubCover"]))
            continue

        if stripped.startswith("# "):
            story.append(Paragraph(sanitize_text(stripped[2:]), styles["HeadingOneCustom"]))
        elif stripped.startswith("## "):
            story.append(Paragraph(sanitize_text(stripped[3:]), styles["HeadingTwoCustom"]))
        elif stripped.startswith("### "):
            story.append(Paragraph(sanitize_text(stripped[4:]), styles["HeadingThreeCustom"]))
        elif stripped.startswith("- "):
            story.append(Paragraph(sanitize_text(stripped[2:]), styles["BulletCustom"], bulletText="•"))
        elif re.match(r"^\d+\.\s", stripped):
            story.append(Paragraph(sanitize_text(re.sub(r"^\d+\.\s", "", stripped)), styles["BulletCustom"], bulletText="•"))
        else:
            story.append(Paragraph(sanitize_text(stripped), styles["Body"]))

    return story


def build_pdf() -> None:
    document = SimpleDocTemplate(
        str(PDF_PATH),
        pagesize=A4,
        rightMargin=1.8 * cm,
        leftMargin=1.8 * cm,
        topMargin=1.8 * cm,
        bottomMargin=1.8 * cm,
    )
    document.build(build_story())


if __name__ == "__main__":
    try:
        build_pdf()
        print(f"Generated {PDF_PATH}")
    except PermissionError:
        PDF_PATH = FALLBACK_PDF_PATH
        build_pdf()
        print(f"Generated fallback PDF at {PDF_PATH}")
