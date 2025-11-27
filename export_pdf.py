"""Convert the generated PowerPoint deck to PDF using PowerPoint COM."""

from pathlib import Path

import win32com.client  # type: ignore


def ppt_to_pdf(ppt_path: Path, pdf_path: Path) -> None:
    """Export the PPTX at ppt_path to a PDF at pdf_path."""
    powerpoint = win32com.client.Dispatch("PowerPoint.Application")
    powerpoint.Visible = True
    try:
        presentation = powerpoint.Presentations.Open(str(ppt_path), WithWindow=False)
        presentation.SaveAs(str(pdf_path), 32)  # 32 = ppSaveAsPDF
        presentation.Close()
    finally:
        powerpoint.Quit()


if __name__ == "__main__":
    ppt_file = Path("Fake_News_Detection.pptx").resolve()
    pdf_file = ppt_file.with_suffix(".pdf")
    if not ppt_file.exists():
        raise FileNotFoundError(f"{ppt_file} not found. Run create_ppt.py first.")
    ppt_to_pdf(ppt_file, pdf_file)
    print(f"Saved PDF to {pdf_file}")

