import streamlit as st
from chains import chain

# ----------------------------------

# Page Configuration

# ----------------------------------

st.set_page_config(
page_title="Hackathon Copilot AI",
page_icon="🏆",
layout="wide"
)

# ----------------------------------

# Custom CSS

# ----------------------------------

st.markdown("""

<style>

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}

.stApp {
    max-width: 1000px;
    margin: auto;
}

.title {
    text-align: center;
    font-size: 3rem;
    font-weight: 700;
    color: #4F46E5;
    margin-bottom: 0;
}

.subtitle {
    text-align: center;
    color: #6B7280;
    font-size: 1.1rem;
    margin-bottom: 2rem;
}

.stButton > button {
    width: 100%;
    background-color: #4F46E5;
    color: white;
    border-radius: 10px;
    height: 3.2rem;
    border: none;
    font-size: 1rem;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #4338CA;
    color: white;
}

</style>

""", unsafe_allow_html=True)

# ----------------------------------

# Header

# ----------------------------------

st.markdown(
"<h1 class='title'>🏆 Hackathon Copilot AI</h1>",
unsafe_allow_html=True
)

st.markdown(
"<p class='subtitle'>Generate stronger hackathon ideas with AI</p>",
unsafe_allow_html=True
)

# ----------------------------------

# Inputs

# ----------------------------------

idea = st.text_area(
"💡 Project Idea",
height=180,
placeholder="Describe your idea..."
)

col1, col2 = st.columns(2)

with col1:
    track = st.text_input(
        "🎯 Hackathon Track",
        placeholder="Healthcare, AI, FinTech..."
    )

with col2:
    stack = st.text_input(
        "💻 Preferred Tech Stack",
        placeholder="Python, React, FastAPI..."
    )

# ----------------------------------

# Button

# ----------------------------------

if st.button("🚀 Analyze Idea"):
    if not idea:
        st.warning("Please enter a project idea.")
        st.stop()

    with st.spinner("Analyzing your idea..."):
        response = chain.invoke({
            "idea": idea,
            "track": track,
            "stack": stack
        })

    st.markdown("---")

    st.markdown("## 📊 Analysis")

    st.markdown(response)

# ----------------------------------

# Footer

# ----------------------------------

st.markdown("---")
st.caption("Built with Streamlit + LangChain + Gemini")
