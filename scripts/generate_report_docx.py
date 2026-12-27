from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


def set_cell_shading(cell, fill_hex: str):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill_hex)
    tcPr.append(shd)


def add_heading_styled(doc: Document, text: str, level: int = 1):
    p = doc.add_heading(text, level=level)
    for run in p.runs:
        run.font.name = "Calibri"
        if level == 1:
            run.font.size = Pt(14)
            run.font.bold = True
            run.font.color.rgb = RGBColor(0x1E, 0x1B, 0x4B)
        else:
            run.font.size = Pt(11.5)
            run.font.bold = True
            run.font.color.rgb = RGBColor(0x43, 0x38, 0xCA)
    p.paragraph_format.space_before = Pt(8 if level == 1 else 5)
    p.paragraph_format.space_after = Pt(3)
    return p


def add_body(doc: Document, text: str, bold_prefix: str = None):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.12
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.bold = True
        r_pre.font.name = "Calibri"
        r_pre.font.size = Pt(10.5)
        r_pre.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10.5)
    r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    return p


def add_bullet(doc: Document, bold_prefix: str, text: str):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.12
    r_pre = p.add_run(bold_prefix)
    r_pre.bold = True
    r_pre.font.name = "Calibri"
    r_pre.font.size = Pt(10.5)
    r_pre.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10.5)
    r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    return p


def build_report(output_path: Path):
    doc = Document()

    for section in doc.sections:
        section.top_margin = Inches(0.7)
        section.bottom_margin = Inches(0.7)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)

    # Title Block
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    title_p.paragraph_format.space_after = Pt(2)
    r_title = title_p.add_run("FittingRoom: Parameter-Efficient Virtual Try-On")
    r_title.bold = True
    r_title.font.name = "Calibri"
    r_title.font.size = Pt(18)
    r_title.font.color.rgb = RGBColor(0x1E, 0x1B, 0x4B)

    sub_p = doc.add_paragraph()
    sub_p.paragraph_format.space_after = Pt(8)
    r_sub = sub_p.add_run(
        "Requirements, System Architecture, and Security Analysis  |  Generative AI Course Project"
    )
    r_sub.font.name = "Calibri"
    r_sub.font.size = Pt(10.5)
    r_sub.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    # 1. Generative System Requirements
    add_heading_styled(doc, "1. Generative System Requirements", level=1)
    add_body(
        doc,
        "FittingRoom is a virtual try-on system built using pretrained diffusion models (CatVTON and IDM-VTON) "
        "without fine-tuning model weights. Because generative image models can invent details, distort faces, "
        "or fail on unfamiliar clothing styles, our requirements focus on the following generative-AI properties:"
    )

    add_bullet(
        doc,
        "Abstention (Honest Refusal on Failure): ",
        "The system must never pretend to generate a result when it cannot. If a user uploads an invalid file, "
        "leaves an input empty, or hits the Hugging Face ZeroGPU daily quota limit, the app must abstain—clearing "
        "the output preview and showing a clear error or quota message instead of returning an unrelated image."
    )
    add_bullet(
        doc,
        "Zero Hallucination Tolerance (Identity & Garment Consistency): ",
        "The generated person must keep their original face, hair, skin tone, and posture, and must wear the exact "
        "garment selected. For our 4 verified benchmark pairs, strict filename matching guarantees 100% input-to-output "
        "consistency. Identity preservation is measured quantitatively using protected-region SSIM (0.8811 for CatVTON "
        "vs. 0.8024 for IDM-VTON)."
    )
    add_bullet(
        doc,
        "Fairness & Cultural Inclusivity: ",
        "Standard Western try-on datasets (VITON-HD, DressCode) assume upper garments end at the waist, which cuts off "
        "traditional South Asian attire. Our system must support both Western shirts/blouses and long Pakistani garments "
        "(Kurta and Kameez) for both male and female models without waist truncation or hand distortion."
    )
    add_bullet(
        doc,
        "Accessibility & Zero-Budget Operation: ",
        "The application must run on a standard CPU-only laptop (Intel UHD 620, 0 GB VRAM) at Rs. 0 hosting cost, "
        "using pre-verified offline benchmark results for instant demos and free cloud GPUs (Google Colab Tesla T4 "
        "and Hugging Face ZeroGPU) for experiments and live custom uploads."
    )

    # 2. System Architecture (Incorporated Components)
    add_heading_styled(doc, "2. System Architecture (Incorporated Components)", level=1)
    add_body(
        doc,
        "Our system uses a lightweight hybrid architecture. Only the components actually built and integrated into "
        "the project are described below:"
    )

    table = doc.add_table(rows=6, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    headers = ["Component", "File / Module", "Role in the System"]
    rows_data = [
        (
            "Web UI & Light-Mode Enforcer",
            "app.py",
            "Gradio interface (localhost:7860) with Studio, Model Comparisons, and Research tabs. "
            "Includes a JS light-mode enforcer for clean display."
        ),
        (
            "Input Validation Guardrails",
            "utils/validation.py",
            "Checks file existence, allowed extensions (.jpg, .jpeg, .png), non-zero size, max file size, "
            "and min/max image dimensions before processing."
        ),
        (
            "Semantic Masking & Ethnic Adaptation",
            "utils/cloth_masker.py",
            "Uses SegFormer human parsing to build an Extended Silhouette Mask (knee-length for Kurta/Kameez) "
            "with morphological hand-exclusion to protect fingers."
        ),
        (
            "Hybrid Inference & Abstention",
            "app.py (run_virtual_tryon)",
            "Loads instant verified outputs for the 4 benchmark pairs; routes custom uploads to Hugging Face "
            "ZeroGPU (yisol/IDM-VTON) via gradio_client, abstaining cleanly on quota errors."
        ),
        (
            "Privacy & Quantitative Evaluation",
            "utils/privacy.py, evaluation/metrics.py",
            "Generates UUID temp paths and auto-purges old uploads. Computes protected-region SSIM "
            "(head & lower body) and CLIP garment similarity."
        ),
    ]

    for c_idx, h_text in enumerate(headers):
        cell = table.rows[0].cells[c_idx]
        set_cell_shading(cell, "1E1B4B")
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(h_text)
        r.bold = True
        r.font.name = "Calibri"
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for r_idx, row_vals in enumerate(rows_data, start=1):
        bg = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_vals):
            cell = table.rows[r_idx].cells[c_idx]
            set_cell_shading(cell, bg)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            r = p.add_run(val)
            r.font.name = "Calibri"
            r.font.size = Pt(9.5)
            if c_idx == 0:
                r.bold = True

    add_body(doc, "")
    add_body(
        doc,
        "Images are preprocessed to 768x1024 RGB, masked with SegFormer, and passed to CatVTON (single UNet + 48.7M "
        "adapter, 4.25 GB peak VRAM on Colab T4, CFG 2.5, 50 DDIM steps) or IDM-VTON (dual UNet, 13.8 GB VRAM).",
        bold_prefix="End-to-End Flow: "
    )

    # 3. Security & Privacy Analysis
    add_heading_styled(doc, "3. Security and Privacy Analysis", level=1)
    add_body(
        doc,
        "Because virtual try-on processes personal photos and connects to external cloud APIs, we implemented "
        "practical security and privacy controls:"
    )

    add_bullet(
        doc,
        "Ephemeral Storage & Auto-Purging (utils/privacy.py): ",
        "User photos are never stored in a permanent database. Temporary files use randomized 12-character UUID "
        "names (get_ephemeral_filepath) so paths cannot be guessed, and purge_file / purge_ephemeral_directory "
        "automatically delete temporary files after use or once they exceed MAX_TEMP_FILE_AGE_SECONDS."
    )
    add_bullet(
        doc,
        "Input Sanitization & Resource Protection (utils/validation.py): ",
        "Every upload is checked for valid image extensions, non-empty bytes, maximum file size, and safe pixel "
        "dimensions. This prevents malformed files or oversized images from crashing the application."
    )
    add_bullet(
        doc,
        "Credential & API Safety (app.py): ",
        "Users can optionally enter a personal Hugging Face token to bypass anonymous ZeroGPU limits. The token "
        "input uses type='password' to mask characters on screen, and no API keys are hardcoded in source code "
        "or committed to the GitHub repository."
    )
    add_bullet(
        doc,
        "Ethical & Misuse Considerations: ",
        "Virtual try-on technology carries deepfake or non-consensual image editing risks. Our academic prototype "
        "reduces this risk by restricting edits strictly to the segmented clothing region (preserving identity), "
        "keeping no user accounts or history, and running locally on localhost:7860."
    )

    doc.save(output_path)
    print(f"Saved report to: {output_path}")


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "FittingRoom_Requirements_Architecture_Security_Report.docx"
    build_report(out)
