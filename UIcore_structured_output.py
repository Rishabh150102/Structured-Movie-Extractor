from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import Optional, List
from langchain_core.output_parsers import PydanticOutputParser

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(page_title="Movie Info Extractor", page_icon="🎬", layout="centered")

# ── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=DM+Sans:wght@300;400;500;600&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    background-color: #0e0e0e !important;
    font-family: 'DM Sans', sans-serif;
}
[data-testid="stAppViewContainer"] > .main { background-color: #0e0e0e !important; }
[data-testid="stHeader"] { background: transparent !important; }
#MainMenu, footer, [data-testid="stToolbar"] { display: none !important; }

.title {
    font-family: 'DM Serif Display', serif;
    font-size: 2.8rem;
    color: #f5c518;
    margin-bottom: 0;
    line-height: 1.1;
}
.subtitle {
    font-size: 0.85rem;
    color: #ffffff44;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 2rem;
}

/* Textarea */
[data-testid="stTextArea"] textarea {
    background: #1a1a1a !important;
    border: 1.5px solid #f5c51833 !important;
    border-radius: 12px !important;
    color: #e8e8e8 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.92rem !important;
    line-height: 1.6 !important;
}
[data-testid="stTextArea"] textarea:focus {
    border-color: #f5c518 !important;
    box-shadow: 0 0 0 2px rgba(245,197,24,0.15) !important;
}

/* Button */
.stButton > button {
    background: #f5c518 !important;
    color: #0e0e0e !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    padding: 0.6rem 2rem !important;
    transition: all 0.2s !important;
}
.stButton > button:hover {
    background: #ffd700 !important;
    box-shadow: 0 4px 20px rgba(245,197,24,0.3) !important;
    transform: translateY(-1px) !important;
}

/* Result cards */
.result-card {
    background: #161616;
    border: 1px solid #f5c51822;
    border-radius: 16px;
    padding: 1.6rem 1.8rem;
    margin-top: 1rem;
}
.field-label {
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: #f5c518aa;
    margin-bottom: 0.3rem;
}
.field-value {
    font-size: 1rem;
    color: #e8e8e8;
    line-height: 1.5;
    margin-bottom: 1.2rem;
}
.field-value.large {
    font-size: 1.5rem;
    font-family: 'DM Serif Display', serif;
    color: #ffffff;
}
.tag {
    display: inline-block;
    background: #f5c51818;
    border: 1px solid #f5c51833;
    color: #f5c518;
    border-radius: 99px;
    padding: 0.2rem 0.75rem;
    font-size: 0.78rem;
    font-weight: 500;
    margin: 0.15rem 0.2rem 0.15rem 0;
}
.summary-box {
    background: #1a1a1a;
    border-left: 3px solid #f5c518;
    border-radius: 0 10px 10px 0;
    padding: 1rem 1.2rem;
    color: #cccccc;
    font-size: 0.92rem;
    line-height: 1.7;
    margin-top: 0.3rem;
}
.rating-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    background: #f5c51818;
    border: 1px solid #f5c51844;
    border-radius: 8px;
    padding: 0.4rem 0.9rem;
    font-size: 1.1rem;
    font-weight: 700;
    color: #f5c518;
    margin-bottom: 1.2rem;
}
hr { border-color: #ffffff0f !important; margin: 1.5rem 0 !important; }
</style>
""", unsafe_allow_html=True)

# ── Model, Schema & Parser (identical to original) ────────────────────────────
@st.cache_resource
def load_model():
    return ChatMistralAI(model="mistral-small-2506")

model = load_model()

class Movie(BaseModel):
    title: str
    release_year: Optional[int]
    genre: List[str]
    director: Optional[str]
    cast: List[str]
    rating: Optional[float]
    summary: str

parser = PydanticOutputParser(pydantic_object=Movie)

prompt = ChatPromptTemplate.from_messages([
    ('system',
     """Extract movie information from the paragraph
     {format_instructions}"""),
    ('human', "Paragraph: {paragraph}")
])

# ── UI ────────────────────────────────────────────────────────────────────────
st.markdown('<p class="title">🎬 Movie Info Extractor</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Structured extraction · Powered by Mistral AI</p>', unsafe_allow_html=True)

para = st.text_area(
    "Enter a paragraph about a movie",
    placeholder="Paste any paragraph about a movie here — plot description, review, trivia...",
    height=180,
    label_visibility="visible"
)

if st.button("Extract Information", use_container_width=True):
    if not para.strip():
        st.warning("Please enter a paragraph before extracting.")
    else:
        with st.spinner("Extracting..."):
            final_prompt = prompt.invoke({
                "paragraph": para,
                "format_instructions": parser.get_format_instructions()
            })
            response = model.invoke(final_prompt)

        st.markdown("---")
        st.markdown("#### 📋 Extracted Information")

        try:
            movie: Movie = parser.parse(response.content)

            # st.markdown('<div class="result-card">', unsafe_allow_html=True)

            # Title
            st.markdown('<div class="field-label">Movie Title</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="field-value large">{movie.title}</div>', unsafe_allow_html=True)

            # Director & Year
            col1, col2 = st.columns(2)
            with col1:
                st.markdown('<div class="field-label">Director</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="field-value">{movie.director or "Not mentioned"}</div>', unsafe_allow_html=True)
            with col2:
                st.markdown('<div class="field-label">Release Year</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="field-value">{movie.release_year or "Not mentioned"}</div>', unsafe_allow_html=True)

            # Rating
            st.markdown('<div class="field-label">Rating</div>', unsafe_allow_html=True)
            if movie.rating:
                st.markdown(f'<div class="rating-badge">⭐ {movie.rating} / 10</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="field-value">Not mentioned</div>', unsafe_allow_html=True)

            # Genre tags
            st.markdown('<div class="field-label">Genre</div>', unsafe_allow_html=True)
            tags = "".join([f'<span class="tag">{g}</span>' for g in movie.genre]) if movie.genre else "Not mentioned"
            st.markdown(f'<div style="margin-bottom:1.2rem">{tags}</div>', unsafe_allow_html=True)

            # Cast tags
            st.markdown('<div class="field-label">Cast</div>', unsafe_allow_html=True)
            cast_tags = "".join([f'<span class="tag">{c}</span>' for c in movie.cast]) if movie.cast else "Not mentioned"
            st.markdown(f'<div style="margin-bottom:1.2rem">{cast_tags}</div>', unsafe_allow_html=True)

            # Summary
            st.markdown('<div class="field-label">Summary</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="summary-box">{movie.summary}</div>', unsafe_allow_html=True)

            st.markdown('</div>', unsafe_allow_html=True)

            # Raw parsed content
            st.markdown("<br>", unsafe_allow_html=True)
            with st.expander("🗂 Raw Parsed Content"):
                st.code(response.content, language="json")

            # Raw parsed content x1
            st.markdown("<br>", unsafe_allow_html=True)
            with st.expander("🗂 Raw Parsed Content x1"):
                st.code(parser.parse(response.content), language="json")

        except Exception:
            # Fallback: show raw response if parsing fails
            st.markdown(response.content)