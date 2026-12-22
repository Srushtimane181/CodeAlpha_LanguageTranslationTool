
import streamlit as st
import requests

st.set_page_config(
    page_title="Lingua | Language Translator",
    page_icon="🌍",
    layout="wide"
)

languages = {
    "English": "en",
    "Hindi": "hi",
    "Marathi": "mr",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Arabic": "ar",
    "Urdu": "ur",
    "Turkish": "tr",
    "Italian": "it"
}

if "source" not in st.session_state:
    st.session_state.source = "English"

if "target" not in st.session_state:
    st.session_state.target = "Hindi"

if "input" not in st.session_state:
    st.session_state.input = ""

if "output" not in st.session_state:
    st.session_state.output = ""


def swap_languages():
    old_source = st.session_state.source
    old_target = st.session_state.target

    st.session_state.source = old_target
    st.session_state.target = old_source

    old_input = st.session_state.input
    old_output = st.session_state.output

    st.session_state.input = old_output
    st.session_state.output = old_input


def clear_text():
    st.session_state.input = ""
    st.session_state.output = ""


# FRONTEND DESIGN
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background: linear-gradient(135deg, #10172f, #171b3b, #252052);
    font-family: 'Inter', sans-serif;
}

.block-container {
    max-width: 1050px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, p, label, span {
    font-family: 'Inter', sans-serif;
}

.hero {
    text-align: center;
    padding: 35px 15px 25px 15px;
}

.hero-icon {
    font-size: 48px;
}

.hero h1 {
    color: white;
    font-size: 45px;
    font-weight: 800;
    margin-bottom: 5px;
}

.hero h1 span {
    color: #a99aff;
}

.hero p {
    color: #c2c5dc;
    font-size: 16px;
}

.section-title {
    color: white;
    font-size: 21px;
    font-weight: 700;
    margin: 15px 0;
}

.stSelectbox label,
.stTextArea label {
    color: #e4e4f5 !important;
    font-weight: 600 !important;
}

.stSelectbox > div > div {
    background-color: #252b4d !important;
    color: white !important;
    border: 1px solid #55517e !important;
    border-radius: 12px !important;
}

.stTextArea textarea {
    background-color: #202644 !important;
    color: white !important;
    border: 1px solid #55517e !important;
    border-radius: 14px !important;
    font-size: 16px !important;
    padding: 15px !important;
}

.stButton button {
    border-radius: 12px !important;
    border: 1px solid #6256a8 !important;
    background: linear-gradient(90deg, #6555d9, #9570ef) !important;
    color: white !important;
    font-weight: 700 !important;
    padding: 10px !important;
    transition: 0.3s ease;
}

.stButton button:hover {
    background: linear-gradient(90deg, #806cf0, #ac8aff) !important;
    border-color: #b5a3ff !important;
    transform: translateY(-2px);
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255,255,255,0.045);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 18px;
    padding: 15px;
}

.result-heading {
    color: #c0adff;
    font-size: 19px;
    font-weight: 700;
    padding: 10px 0;
}

.footer {
    text-align: center;
    color: #9298b8;
    font-size: 13px;
    padding: 35px 0 10px 0;
}

hr {
    border-color: rgba(255,255,255,0.12);
}
</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown("""
<div class="hero">
    <div class="hero-icon">🌍</div>
    <h1>Lingua <span>Translator</span></h1>
    <p>Break language barriers. Connect with the world.</p>
</div>
""", unsafe_allow_html=True)


# LANGUAGE SELECTION
st.markdown('<div class="section-title">Choose Your Languages</div>',
            unsafe_allow_html=True)

c1, c2, c3 = st.columns([5, 1, 5])

with c1:
    st.selectbox(
        "Translate From",
        list(languages.keys()),
        key="source"
    )

with c2:
    st.write("")
    st.write("")
    st.button(
        "⇄",
        use_container_width=True,
        on_click=swap_languages
    )

with c3:
    st.selectbox(
        "Translate To",
        list(languages.keys()),
        key="target"
    )


# TEXT INPUT AND OUTPUT
st.markdown('<div class="section-title">Translation Workspace</div>',
            unsafe_allow_html=True)

left, right = st.columns(2)

with left:
    with st.container(border=True):
        st.markdown("### ✍️ Original Text")
        st.text_area(
            "Enter your text",
            key="input",
            height=220,
            placeholder="Start typing your text here..."
        )
        st.caption("Maximum 500 bytes per request")

with right:
    with st.container(border=True):
        st.markdown("### ✨ Translation Result")

        if st.session_state.output:
            st.text_area(
                "Translated text",
                value=st.session_state.output,
                height=220,
                disabled=True
            )
        else:
            st.markdown("""
            <div style="
                height:220px;
                background:#202644;
                border:1px dashed #77719e;
                border-radius:12px;
                display:flex;
                align-items:center;
                justify-content:center;
                color:#a9a9c7;
                text-align:center;">
                Your translated text will appear here...
            </div>
            """, unsafe_allow_html=True)


# ACTION BUTTONS
st.write("")

b1, b2 = st.columns([3, 1])

with b1:
    translate = st.button(
        "🌐  Translate Now",
        use_container_width=True
    )

with b2:
    st.button(
        "🗑️  Clear",
        use_container_width=True,
        on_click=clear_text
    )


# TRANSLATION LOGIC
if translate:

    text = st.session_state.input
    source = st.session_state.source
    target = st.session_state.target

    if not text.strip():
        st.warning("Please enter some text.")

    elif source == target:
        st.warning("Please select different languages.")

    elif len(text.encode("utf-8")) > 500:
        st.warning("Text must be within 500 bytes.")

    else:
        try:
            with st.spinner("Translating your text..."):

                url = "https://api.mymemory.translated.net/get"

                params = {
                    "q": text,
                    "langpair": (
                        languages[source] + "|" + languages[target]
                    )
                }

                response = requests.get(
                    url,
                    params=params,
                    timeout=20
                )

                response.raise_for_status()
                data = response.json()

                if data.get("responseStatus") == 200:
                    st.session_state.output = (
                        data["responseData"]["translatedText"]
                    )

                    st.success("Your translation is ready!")

                    st.rerun()

                else:
                    st.error(
                        data.get("responseDetails", "Translation failed.")
                    )

        except requests.exceptions.RequestException:
            st.error("Connection error. Please try again.")

        except Exception as e:
            st.error("Something went wrong.")
            st.write(str(e))


# COPY RESULT
if st.session_state.output:
    st.write("")
    st.code(st.session_state.output, language=None)

    st.caption("Use the copy icon above to copy your translation.")


# FOOTER
st.markdown("""
<div class="footer">
    🌍 Lingua Translator | Built with Python & Streamlit
    <br><br>
    CodeAlpha Artificial Intelligence Internship
</div>
""", unsafe_allow_html=True)
