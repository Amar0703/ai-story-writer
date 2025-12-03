import sys
import os

# Add project root to Python path so imports like 'src.xyz' work
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# app/streamlit_app.py
import streamlit as st
from dotenv import load_dotenv
import os
from fpdf import FPDF

load_dotenv()  # loads .env

from src.prompt_builder import build_prompt
from src.story_generator import generate_story
from src.sentiment_checker import check_tone
# from src.coherence_checker import coherence_score
# from src.polish_story import paraphrase_text

st.set_page_config(page_title="AI Story Writer", layout="wide")

st.sidebar.title("Story Controls")
topic = st.sidebar.text_input("Topic / Theme", value="a lonely lighthouse")
protagonist = st.sidebar.text_input("Protagonist name (optional)", value="Asha")
setting = st.sidebar.text_input("Setting (optional)", value="a stormy coastal town")
style = st.sidebar.selectbox("Style", ["Mystery","Horror","Sci-fi","Romance","Comedy","Inspirational"])
tone = st.sidebar.selectbox("Tone", ["Positive","Neutral","Dark"])
length = st.sidebar.radio("Length", ["short","medium","long"])
temperature = st.sidebar.slider("Creativity (temperature)", 0.1, 1.2, 0.9)

if st.sidebar.button("Generate Story"):
    with st.spinner("Generating..."):
        prompt = build_prompt(topic, style, tone, length, protagonist, setting)
        max_len_map = {"short":250, "medium":450, "long":800}
        raw = generate_story(prompt, max_length=max_len_map.get(length,450), temperature=temperature)
        polished = raw
        tone_pred = check_tone(polished)
        coh = None



    st.subheader("Generated Story")
    st.write(f"**Prompt used:** {prompt}")
    st.markdown("---")
    st.write(polished)

    st.markdown("### Evaluation")
    st.write(f"- Tone predicted: **{tone_pred['label']}** ({tone_pred['score']:.2f})")
    if coh is not None:
        st.write(f"– Coherence score: **{coh:.2f}**")
    st.markdown("---")

    # Download as PDF
    from fpdf import FPDF

    def create_pdf(text, title="AI Story"):
        pdf = FPDF()
        pdf.add_page()
        pdf.set_auto_page_break(auto=True, margin=15)

        font_path = "fonts/DejaVuSans.ttf"
        pdf.add_font("DejaVu", "", font_path, uni=True)
        pdf.set_font("DejaVu", size=12)

        pdf.multi_cell(0, 10, text)

        # FIX: FPDF returns bytearray → convert to bytes
        pdf_bytes = pdf.output(dest="S")
        return bytes(pdf_bytes)






    pdf_bytes = create_pdf(polished, title=f"{topic} - {style}")
    st.download_button(
        label="Download Story as PDF",
        data=pdf_bytes,
        file_name="story.pdf",
        mime="application/pdf",
    )


