from pptx import Presentation


def add_bullet_slide(prs: Presentation, title: str, bullets: list[str]) -> None:
    """Add a bullet slide with the provided title and points."""
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = title
    text_frame = slide.shapes.placeholders[1].text_frame
    text_frame.text = bullets[0]
    for point in bullets[1:]:
        p = text_frame.add_paragraph()
        p.text = point


def build_ppt(output_path: str = "Fake_News_Detection.pptx") -> None:
    prs = Presentation()

    # Slide 1 – Title
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    slide.shapes.title.text = "Fake News Detection Using Machine Learning"
    slide.placeholders[1].text = (
        "Mini Project – AI & Data Science\n"
        "Student Name: Wasee\n"
        "College: S.G. Balekundri Institute of Technology"
    )

    add_bullet_slide(prs, "Introduction", [
        "Fake news spreads quickly on social media.",
        "People cannot easily detect whether a headline is real or fake.",
        "Machine Learning helps classify news automatically."
    ])

    add_bullet_slide(prs, "Objective", [
        "Build an ML model that predicts if a headline is REAL or FAKE.",
        "Use NLP preprocessing with TF-IDF features.",
        "Train & compare Logistic Regression and Naive Bayes."
    ])

    add_bullet_slide(prs, "Dataset", [
        "Small CSV of labeled news headlines (REAL/FAKE).",
        "Preprocessing: lowercase, cleaned text, punctuation removed.",
        "TF-IDF converts text into numerical vectors."
    ])

    add_bullet_slide(prs, "Methodology", [
        "Data preprocessing",
        "TF-IDF vectorization",
        "Train Logistic Regression",
        "Train Naive Bayes",
        "Compare accuracy and select best model"
    ])

    add_bullet_slide(prs, "Model Used", [
        "Logistic Regression classifier",
        "Multinomial Naive Bayes classifier",
        "Best performing model deployed for predictions"
    ])

    add_bullet_slide(prs, "System Architecture", [
        "User inputs a headline",
        "Text preprocessing (clean & tokenize)",
        "TF-IDF vectorizer transforms text",
        "ML model predicts label",
        "Output displayed as REAL or FAKE"
    ])

    add_bullet_slide(prs, "Results", [
        "Accuracy around 90%+ on held-out test data (example).",
        "Headlines predicted correctly in most cases.",
        "Real-time prediction via CLI or Streamlit interface."
    ])

    add_bullet_slide(prs, "Applications", [
        "Social media monitoring",
        "News verification",
        "Online fraud detection",
        "Automated content filtering"
    ])

    add_bullet_slide(prs, "Conclusion", [
        "ML with simple NLP can detect fake news effectively.",
        "TF-IDF + Logistic Regression/Naive Bayes yield strong baseline.",
        "Future work: add bigger datasets or deep learning models."
    ])

    slide = prs.slides.add_slide(prs.slide_layouts[0])
    slide.shapes.title.text = "Thank You"
    slide.placeholders[1].text = "Questions?"

    prs.save(output_path)
    print(f"Saved presentation to {output_path}")


if __name__ == "__main__":
    build_ppt()

