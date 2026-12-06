from pathlib import Path
from urllib.parse import quote_plus

import streamlit as st
from src.core import generate_text, generate_image, make_speech, extract_text
from src.robot import render_robot
from src.tokenizers import compare_tokenizers
from src.prompts import PROMPTS, PERSONAS
from src.theme import apply_nexus_theme, render_nexi_robot

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="NEXUS AI STUDIO",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

apply_nexus_theme()

# ============================================================
# SESSION STATE
# ============================================================

if "history" not in st.session_state:
    st.session_state.history = []

if "mood" not in st.session_state:
    st.session_state.mood = "Curious"

if "temperature" not in st.session_state:
    st.session_state.temperature = 0.6

if "max_tokens" not in st.session_state:
    st.session_state.max_tokens = 1200

if "prompt_draft" not in st.session_state:
    st.session_state.prompt_draft = ""


# ============================================================
# NEXUS VISUAL SYSTEM + NEXI ROBOT
# ============================================================

st.markdown("""
<style>

:root {
    --ink: #090711;
    --violet: #9B6BFF;
    --pink: #FF477E;
    --green: #55F7A5;
    --cyan: #43E7FF;
    --amber: #FFC66D;
}

.stApp,
[data-testid="stAppViewContainer"] {
    background: #090711;
    color: #F5F0FF;
}

[data-testid="stMain"] {
    background:
        radial-gradient(ellipse at 8% 5%,
        rgba(155,107,255,.24), transparent 32%),
        radial-gradient(ellipse at 92% 18%,
        rgba(255,71,126,.17), transparent 30%),
        radial-gradient(ellipse at 50% 100%,
        rgba(67,231,255,.13), transparent 38%),
        #090711;
}

[data-testid="stSidebar"] {
    background: linear-gradient(
        155deg,
        #211333,
        #10101C 58%,
        #28121F
    ) !important;
    border-right: 1px solid #60418C;
}

[data-testid="stSidebar"] * {
    color: #F2EAFE;
}

h1, h2, h3 {
    color: #FBF8FF !important;
    letter-spacing: -.035em;
}

.block-container {
    padding-top: 1.6rem;
    max-width: 1450px;
}

/* BUTTONS */

.stButton > button,
.stDownloadButton > button,
.stLinkButton > a {
    border: 1px solid rgba(196,164,255,.55);
    border-radius: 13px;
    background: linear-gradient(105deg,#8051E8,#D83C83);
    color: white;
    font-weight: 750;
    box-shadow: 0 0 18px #8B5CF633;
    transition: .2s;
}

.stButton > button:hover,
.stDownloadButton > button:hover,
.stLinkButton > a:hover {
    border-color: #55F7A5;
    box-shadow: 0 0 24px #55F7A555;
    transform: translateY(-2px);
    color: white;
}

/* INPUTS */

.stTextArea textarea,
.stTextInput input,
.stSelectbox [data-baseweb="select"],
.stNumberInput input {
    background: #171323 !important;
    color: #fff !important;
    border: 1px solid #7353A4 !important;
    border-radius: 12px !important;
}

/* METRICS */

[data-testid="stMetric"] {
    background: linear-gradient(140deg,#25183B,#191323);
    border: 1px solid #7655A2;
    border-radius: 17px;
    padding: 15px;
}

[data-testid="stMetricValue"] {
    color: #55F7A5 !important;
}

/* TABS */

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    background: #21182F;
    border-radius: 10px 10px 0 0;
    padding: 10px 15px;
}

.stTabs [aria-selected="true"] {
    border-bottom: 2px solid #55F7A5 !important;
    color: white !important;
}

/* EXPANDERS */

[data-testid="stExpander"] {
    background: #171323;
    border: 1px solid #523A70;
    border-radius: 13px;
}

/* HERO */

.nexus-hero {
    padding: 27px 30px;
    border: 1px solid #7655A2;
    border-radius: 24px;
    background: linear-gradient(
        115deg,
        #211436dd,
        #251127bb 55%,
        #10202add
    );
    box-shadow: 0 16px 55px #0008;
    position: relative;
    overflow: hidden;
}

.nexus-kicker {
    color: #55F7A5;
    font-size: .78rem;
    font-weight: 800;
    letter-spacing: .22em;
    text-transform: uppercase;
}

.nexus-title {
    font-size: clamp(2.2rem,5vw,4.3rem);
    line-height: 1;
    font-weight: 950;
    background: linear-gradient(
        90deg,
        #fff,
        #C6A5FF 38%,
        #FF7CA8 72%,
        #55F7A5
    );
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    margin: .5rem 0;
}

.nexus-sub {
    color: #D8CDEB;
    font-size: 1.05rem;
    max-width: 720px;
}

/* CONTENT CARDS */

.nexus-card {
    background: linear-gradient(
        145deg,
        #211832dd,
        #14111fdd
    );
    border: 1px solid #684A8C;
    border-radius: 18px;
    padding: 18px;
    height: 100%;
}

.nexus-card small {
    color: #55F7A5;
    font-weight: 800;
    letter-spacing: .12em;
}

/* ============================================================
   NEXI MINI STUDY ROBOT
   ============================================================ */

.nexi-mini-stage {
    margin: 15px 0 20px;
    padding: 15px 8px;
    text-align: center;
    border: 1px solid rgba(155,107,255,.65);
    border-radius: 20px;
    background:
        radial-gradient(
            circle at 50% 30%,
            rgba(67,231,255,.19),
            transparent 55%
        ),
        linear-gradient(
            145deg,
            rgba(155,107,255,.18),
            rgba(255,71,126,.12),
            #090711
        );
    box-shadow: 0 0 20px #9B6BFF22;
}

.nexi-mini {
    position: relative;
    width: 125px;
    height: 125px;
    margin: 0 auto 8px;
    animation: nexi-float 3s ease-in-out infinite;
    filter: drop-shadow(0 0 13px #43E7FF66);
}

.nexi-mini-head {
    position: absolute;
    left: 17px;
    top: 5px;
    width: 90px;
    height: 67px;
    border-radius: 29px 29px 25px 25px;
    background: linear-gradient(
        145deg,
        #FFFFFF,
        #BFCBE2 55%,
        #8294B8
    );
    border: 2px solid #EAF5FF;
    box-shadow: inset -6px -6px 10px #7185A5;
    z-index: 2;
}

.nexi-mini-face {
    position: absolute;
    inset: 9px;
    border-radius: 20px;
    background: linear-gradient(145deg,#071A2B,#101C36);
    border: 1px solid #5BCBEE;
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 17px;
}

.nexi-mini-eye {
    width: 9px;
    height: 13px;
    border-radius: 50%;
    background: #50F4FF;
    box-shadow: 0 0 10px #50F4FF;
    animation: nexi-blink 4s infinite;
}

.nexi-mini-mouth {
    position: absolute;
    width: 17px;
    height: 7px;
    bottom: 7px;
    border-bottom: 2px solid #55F7A5;
    border-radius: 50%;
}

.nexi-mini-ear {
    position: absolute;
    top: 26px;
    width: 10px;
    height: 22px;
    border-radius: 8px;
    background: linear-gradient(#43E7FF,#9B6BFF);
}

.nexi-mini-ear.left {
    left: 8px;
}

.nexi-mini-ear.right {
    right: 8px;
}

.nexi-mini-body {
    position: absolute;
    left: 38px;
    top: 72px;
    width: 48px;
    height: 42px;
    border-radius: 15px 15px 20px 20px;
    background: linear-gradient(145deg,#F7FBFF,#9AAAC7);
    border: 2px solid #DDEBFF;
}

.nexi-mini-core {
    position: absolute;
    left: 15px;
    top: 11px;
    width: 14px;
    height: 14px;
    border-radius: 50%;
    background: #55F7A5;
    box-shadow: 0 0 14px #55F7A5;
}

.nexi-mini-arm {
    position: absolute;
    top: 77px;
    width: 12px;
    height: 30px;
    border-radius: 12px;
    background: linear-gradient(#EAF5FF,#899BB8);
    transform-origin: top center;
}

.nexi-mini-arm.left {
    left: 27px;
    transform: rotate(25deg);
}

.nexi-mini-arm.right {
    right: 14px;
    transform: rotate(-65deg);
    animation: nexi-point 2s ease-in-out infinite;
}

.nexi-mini-hand {
    position: absolute;
    bottom: -5px;
    right: -4px;
    width: 13px;
    height: 10px;
    border-radius: 50%;
    background: #55F7A5;
    box-shadow: 0 0 9px #55F7A5;
}

.nexi-mini-name {
    color: #55F7A5;
    font-size: 18px;
    font-weight: 950;
    letter-spacing: 3px;
}

.nexi-mini-caption {
    color: #43E7FF;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.4px;
    margin-top: 3px;
}

.nexi-intro {
    margin: 12px 2px 2px;
    padding: 10px;
    border: 1px solid #7655A2;
    border-radius: 12px;
    background: #211832;
    color: #F5F0FF;
    font-size: 12px;
    line-height: 1.6;
}

/* WORKSPACE NAVIGATION */

[data-testid="stSidebar"] [data-testid="stRadio"] > div {
    gap: 7px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background: linear-gradient(
        100deg,
        rgba(155,107,255,.15),
        rgba(255,71,126,.10)
    );
    border: 1px solid #60418C;
    border-radius: 11px;
    padding: 7px 10px;
    transition: .2s;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    border-color: #55F7A5;
    background: #38234D;
}

@keyframes nexi-float {
    0%,100% { transform: translateY(0) rotate(-2deg); }
    50% { transform: translateY(-7px) rotate(2deg); }
}

@keyframes nexi-blink {
    0%,45%,49%,100% { transform: scaleY(1); }
    47% { transform: scaleY(.12); }
}

@keyframes nexi-point {
    0%,100% { transform: rotate(-65deg); }
    50% { transform: rotate(-85deg); }
}

/* DASHBOARD ROBOT */

.nexus-robot {
    height: 180px;
    display: flex;
    align-items: center;
    justify-content: center;
    position: relative;
}

.bot {
    width: 112px;
    height: 126px;
    position: relative;
    animation: nexi-float 3s ease-in-out infinite;
    filter: drop-shadow(0 0 22px #5CEBFF77);
}

.bot-head {
    position: absolute;
    left: 9px;
    top: 5px;
    width: 94px;
    height: 76px;
    border-radius: 38px 38px 30px 30px;
    background: linear-gradient(145deg,#fff,#BFCBE2 55%,#8294B8);
    border: 3px solid #EAF5FF;
}

.bot-face {
    position: absolute;
    inset: 10px 9px 12px;
    border-radius: 26px;
    background: linear-gradient(145deg,#071A2B,#101C36);
    border: 1px solid #5BCBEE;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 19px;
}

.bot-eye {
    width: 10px;
    height: 15px;
    border-radius: 50%;
    background: #50F4FF;
    box-shadow: 0 0 12px #50F4FF;
    animation: nexi-blink 4s infinite;
}

.bot-smile {
    position: absolute;
    top: 42px;
    width: 18px;
    height: 8px;
    border-bottom: 2px solid #50F4FF;
    border-radius: 50%;
}

.bot-ear {
    position: absolute;
    top: 28px;
    width: 13px;
    height: 28px;
    border-radius: 8px;
    background: linear-gradient(#D9E6F8,#788DAE);
    border: 2px solid #C7E9FF;
}

.bot-ear.left { left: -5px; }
.bot-ear.right { right: -5px; }

.bot-body {
    position: absolute;
    left: 28px;
    top: 83px;
    width: 56px;
    height: 43px;
    border-radius: 20px;
    background: linear-gradient(145deg,#F7FBFF,#9AAAC7);
    border: 2px solid #DDEBFF;
}

.bot-core {
    position: absolute;
    left: 48px;
    top: 96px;
    width: 16px;
    height: 16px;
    border-radius: 50%;
    background: #8C5BFF;
    box-shadow: 0 0 15px #A16BFF;
}

.bot-arm {
    position: absolute;
    top: 89px;
    width: 13px;
    height: 33px;
    border-radius: 12px;
    background: linear-gradient(#EAF5FF,#899BB8);
    transform-origin: top;
}

.bot-arm.left {
    left: 17px;
    transform: rotate(25deg);
    animation: wave 2.5s infinite;
}

.bot-arm.right {
    right: 17px;
    transform: rotate(-25deg);
}

@keyframes wave {
    0%,100% { transform: rotate(25deg); }
    50% { transform: rotate(55deg); }
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# NEXI MOOD MESSAGES
# ============================================================

moods = {
    "Curious": "Let's discover something new together!",
    "Happy": "Yay! Let's create something brilliant!",
    "Thinking": "Let's solve this step by step.",
    "Encouraging": "You've got this! Keep learning!",
    "Celebrating": "Amazing work! You're on fire!"
}


# ================= NEXUS SIDEBAR =================

moods = {
    "Curious": "Let's discover something new together! ✨",
    "Happy": "Yay! Let's create something brilliant! 💜",
    "Thinking": "I'm thinking through this with you. 🧠",
    "Encouraging": "You've got this! One step at a time! 💚",
    "Celebrating": "Amazing work! Keep shining! 🎉"
}

pages = [
    "🚀 Dashboard",
    "📝 Text Studio",
    "🎭 Prompt Lab",
    "🧩 Tokenizer Lab",
    "🖼️ Image Studio",
    "🔊 Voice Studio",
    "🎬 Video Prompt Lab",
    "📚 Learn & Explore",
    "🧠 Reasoning Lab",
    "🗂️ My Library"
]

if "active_page" not in st.session_state:
    st.session_state.active_page = pages[0]

with st.sidebar:

    st.markdown("## ✦ NEXUS AI STUDIO")
    st.caption("GENERATIVE AI • LLM LAB • LEARNING COMPANION")
    st.divider()

    # ANIMATED NEXI ROBOT
    render_nexi_robot(
        "Hey Innovator! 👋 I'm NEXI. "
        "Choose a workspace below. Let's explore together!"
    )

    st.markdown("""
    <div style="
        text-align:center;
        margin:8px 0 14px;
        padding:12px;
        border-radius:14px;
        background:linear-gradient(120deg,#382052,#24152F,#17313A);
        border:1px solid #9B6BFF;
    ">
        <div style="
            color:#55F7A5;
            font-size:13px;
            font-weight:900;
            letter-spacing:1.5px;">
            ✨ EXPLORE YOUR WORKSPACE
        </div>
        <div style="
            color:#D8CDEB;
            font-size:11px;
            margin-top:5px;">
            NEXI is ready to guide you!
        </div>
    </div>
    """, unsafe_allow_html=True)

    # WORKSPACE NAVIGATION BUTTONS
    for workspace in pages:

        is_active = (
            st.session_state.active_page == workspace
        )

        if st.button(
            ("✦ " if is_active else "　") + workspace,
            key="nav_" + workspace,
            use_container_width=True,
            type="primary" if is_active else "secondary"
        ):
            st.session_state.active_page = workspace
            st.rerun()

    # Current page used by the rest of app.py
    page = st.session_state.active_page

    st.divider()

    st.markdown("### 💫 NEXI'S MOOD")

    mood = st.selectbox(
        "Choose NEXI's personality",
        list(moods.keys()),
        key="mood"
    )

    st.info("🤖 NEXI SAYS\n\n" + moods[mood])

    st.divider()

    st.markdown("### 🎨 CREATIVE CONTROL CENTRE")

    st.session_state["temperature"] = st.slider(
        "Creativity level",
        0.0, 1.0, 0.6, 0.1,
        key="creativity_control"
    )

    st.session_state["max_tokens"] = st.slider(
        "Response length",
        256, 4096, 1200, 256,
        key="response_control"
    )

    st.divider()

    st.markdown("""
    <div style="
        padding:14px;
        border-radius:15px;
        background:linear-gradient(135deg,
        rgba(255,181,71,.17),
        rgba(255,49,85,.12));
        border:1px solid rgba(255,181,71,.4);
    ">
        <div style="color:#FFB547;font-weight:900;
        font-size:12px;letter-spacing:1px;">
            💡 NEXUS QUICK TIP
        </div>
        <div style="color:#F5F0FF;font-size:12px;
        margin-top:8px;line-height:1.6;">
            Give your AI clear instructions. Include
            context, goals and your preferred output format
            to get more useful results.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align:center;padding:18px 5px;">
        <div style="color:#B8A7DC;font-size:10px;font-weight:700;">
            BUILT FOR AI INNOVATORS
        </div>
        <div style="color:#39FF88;font-size:10px;margin-top:8px;">
            SKILL NEXIS • WEEK 1
        </div>
        <div style="color:#00E5FF;font-size:10px;margin-top:8px;">
            CREATE • EXPLORE • INNOVATE
        </div>
    </div>
    """, unsafe_allow_html=True)

# ================= END SIDEBAR =================

# ============================================================
# COMMON FUNCTIONS
# ============================================================

def header(title, subtitle):
    st.markdown(
        f"""
        <div class="nexus-hero">
            <div class="nexus-kicker">
                NEXUS AI STUDIO / INTERACTIVE LAB
            </div>
            <div class="nexus-title">{title}</div>
            <div class="nexus-sub">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def run_text(
    prompt,
    system="You are NEXUS, a helpful, accurate and friendly AI learning assistant.",
    temperature=None,
    max_tokens=None
):
    temperature = (
        st.session_state.get("temperature", 0.6)
        if temperature is None else temperature
    )

    max_tokens = (
        st.session_state.get("max_tokens", 1200)
        if max_tokens is None else max_tokens
    )

    with st.spinner("NEXUS is thinking..."):
        answer = generate_text(
            prompt,
            system,
            temperature,
            max_tokens
        )

    st.session_state.history.append({
        "kind": "text",
        "title": prompt[:70],
        "content": answer
    })

    return answer


def show_answer(answer, filename="nexus_output.txt"):
    st.markdown("### ✨ Result")
    st.markdown(answer)

    st.download_button(
        "⬇️ Download result (.txt)",
        answer,
        file_name=filename,
        mime="text/plain"
    )


# ============================================================
# DASHBOARD
# ============================================================

if page == "🚀 Dashboard":

    header(
        "Create beyond limits.",
        "A colourful, hands-on Generative AI workspace for writing, "
        "prompts, tokenization, images, voice and learning."
    )

    c1, c2 = st.columns([1.7, 1])

    with c1:
        st.markdown("### Your AI playground, all in one place")

        st.write(
            "Explore ideas, turn rough thoughts into polished work, "
            "understand LLM building blocks and save your best outputs."
        )

        st.markdown("""
        <div class="nexus-card">
            <small>✦ TODAY'S CREATIVE MISSION</small>
            <h3>Think it. Prompt it. Build it.</h3>
            <p>
                Try a 5-line summary, compare tokenizers,
                generate an original visual, or create a voice narration.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        render_robot(moods[st.session_state.mood], st.session_state.mood)

    st.write("")

    cols = st.columns(4)

    for col, (num, label) in zip(
        cols,
        [
            ("20+", "Prompt templates"),
            ("05", "AI personas"),
            ("03", "Tokenizer methods"),
            ("07", "Voice languages")
        ]
    ):
        col.metric(label, num)

    st.markdown("### ✨ Jump into a studio")

    cards = st.columns(3)

    for col, emoji, title, desc in zip(
        cards,
        ["📝", "🖼️", "🧩"],
        ["Text Studio", "Image Studio", "Tokenizer Lab"],
        [
            "Summarize, rewrite and draft",
            "Create original visuals from prompts",
            "Explore BPE, WordPiece and SentencePiece"
        ]
    ):
        col.markdown(
            f"""
            <div class="nexus-card">
                <small>{emoji} STUDIO</small>
                <h3>{title}</h3>
                <p>{desc}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.info(
        "Tip: Add your Gemini API key in the .env file to enable "
        "live AI features. Local prompt and tokenizer learning tools "
        "remain available without it."
    )


# ============================================================
# TEXT STUDIO
# ============================================================

elif page == "📝 Text Studio":

    header(
        "Text Studio",
        "Summarize documents, rewrite paragraphs, draft content "
        "and explain code with Gemini."
    )

    mode = st.selectbox(
        "Choose a task",
        [
            "Summarize text",
            "Rewrite / improve",
            "Email draft",
            "Explain code",
            "Study notes",
            "Custom assistant"
        ]
    )

    uploaded = st.file_uploader(
        "Optional: upload a TXT, PDF or DOCX file",
        type=["txt", "pdf", "docx"]
    )

    source = st.text_area(
        "Paste your text or describe what you need",
        height=220,
        placeholder="Paste text here..."
    )

    if uploaded:
        try:
            source = extract_text(uploaded)
            st.success("File text extracted successfully.")
        except Exception as e:
            st.warning(f"Could not read that file: {e}")

    tone = st.selectbox(
        "Tone",
        [
            "Clear and professional",
            "Friendly",
            "Academic",
            "Concise",
            "Creative"
        ]
    )

    if st.button("✨ Generate", type="primary", use_container_width=True):

        task = {
            "Summarize text":
                "Summarize the following accurately. Use headings and key points.",
            "Rewrite / improve":
                "Rewrite the following for clarity, flow and grammar while preserving meaning.",
            "Email draft":
                "Draft a complete, polished email based on these details.",
            "Explain code":
                "Explain this code step by step, including inputs, outputs and potential issues.",
            "Study notes":
                "Create structured study notes with definitions, key points and a short example.",
            "Custom assistant":
                "Respond helpfully to this request."
        }[mode]

        if not source.strip():
            st.warning("Please enter text or upload a document first.")

        else:
            try:
                show_answer(
                    run_text(f"{task}\nTone: {tone}\n\n{source}"),
                    "nexus_text_result.txt"
                )
            except Exception as e:
                st.error(str(e))


# ============================================================
# PROMPT LAB
# ============================================================

elif page == "🎭 Prompt Lab":

    header(
        "Prompt Lab",
        "Learn prompt engineering with reusable templates "
        "and five distinct AI personas."
    )

    tab1, tab2 = st.tabs([
        "Prompt library",
        "Persona playground"
    ])

    with tab1:

        category = st.selectbox(
            "Filter prompts",
            ["All"] + sorted(set(x["category"] for x in PROMPTS))
        )

        selected = [
            x for x in PROMPTS
            if category == "All" or x["category"] == category
        ]

        for item in selected:

            with st.expander(
                f"{item['emoji']} {item['title']} · {item['category']}"
            ):

                st.write(item["description"])
                st.code(item["prompt"], language="text")

                st.button(
                    "Use this prompt",
                    key="use_" + item["id"],
                    on_click=lambda p=item["prompt"]:
                        st.session_state.update(prompt_draft=p)
                )

        st.text_area(
            "Customize a prompt",
            key="prompt_draft",
            height=120
        )

        if st.button("Run prompt"):

            prompt = st.session_state.get("prompt_draft", "")

            if not prompt.strip():
                st.warning("Enter or select a prompt first.")
            else:
                try:
                    show_answer(run_text(prompt))
                except Exception as e:
                    st.error(str(e))

    with tab2:

        persona = st.selectbox(
            "Choose a persona",
            list(PERSONAS)
        )

        st.markdown(
            f"""
            <div class="nexus-card">
                <small>PERSONA PROFILE</small>
                <h3>{PERSONAS[persona]['tagline']}</h3>
                <p>{PERSONAS[persona]['description']}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        question = st.text_area(
            "What should this persona help you with?",
            height=130
        )

        if st.button("Chat with persona", type="primary"):

            if question.strip():
                try:
                    show_answer(
                        run_text(
                            question,
                            PERSONAS[persona]["system"]
                        )
                    )
                except Exception as e:
                    st.error(str(e))
            else:
                st.warning("Enter a question first.")


# ============================================================
# TOKENIZER LAB
# ============================================================

elif page == "🧩 Tokenizer Lab":

    header(
        "Tokenizer Lab",
        "Compare how BPE, WordPiece and SentencePiece "
        "break the same text into tokens."
    )

    corpus = st.text_area(
        "Enter a shared sample",
        value=(
            "Generative AI helps developers build useful applications. "
            "Tokenization is a key NLP step!"
        ),
        height=120
    )

    if st.button("Compare tokenizers", type="primary"):

        try:
            results = compare_tokenizers(corpus)

            cols = st.columns(3)

            for col, (name, data) in zip(cols, results.items()):

                with col:
                    st.markdown(
                        f"""
                        <div class="nexus-card">
                            <small>{name.upper()}</small>
                            <h3>{data['count']} tokens</h3>
                            <p>{data['note']}</p>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    st.write(data["tokens"])

        except Exception as e:
            st.error(f"Tokenizer error: {e}")

    st.caption(
        "Educational comparison: exact token boundaries depend on "
        "the vocabulary and pre-trained tokenizer. The fallback mode "
        "is illustrative, not a production model tokenizer."
    )


# ============================================================
# IMAGE STUDIO
# ============================================================

elif page == "🖼️ Image Studio":

    header(
        "Image Studio",
        "Turn a clear idea into an original visual. Image generation "
        "requires an image-capable Gemini model and API access."
    )

    prompt = st.text_area(
        "Describe your image",
        height=130,
        placeholder=(
            "A tiny friendly white AI robot with a glowing cyan face, "
            "cinematic neon violet studio..."
        )
    )

    col1, col2 = st.columns(2)

    with col1:
        aspect = st.selectbox(
            "Aspect ratio",
            ["1:1", "16:9", "9:16", "4:3", "3:2"]
        )

    with col2:
        style = st.selectbox(
            "Visual style",
            [
                "Cinematic 3D",
                "Photorealistic",
                "Digital illustration",
                "Minimal vector",
                "Anime-inspired",
                "Editorial poster"
            ]
        )

    if st.button(
        "🎨 Generate image",
        type="primary",
        use_container_width=True
    ):

        if not prompt.strip():
            st.warning("Describe the image first.")

        else:
            try:
                with st.spinner("Creating your visual..."):

                    img = generate_image(
                        f"{style} style. {prompt}",
                        aspect
                    )

                st.image(img, use_container_width=True)

                st.download_button(
                    "⬇️ Download PNG",
                    img.getvalue(),
                    file_name="nexus_generated_image.png",
                    mime="image/png"
                )

                st.session_state.history.append({
                    "kind": "image",
                    "title": prompt[:70],
                    "content": "Generated image"
                })

            except Exception as e:
                st.error(str(e))


# ============================================================
# VOICE STUDIO
# ============================================================

elif page == "🔊 Voice Studio":

    header(
        "Voice Studio",
        "Convert your own text into spoken audio and download "
        "an MP3 for revision or presentations."
    )

    text = st.text_area(
        "Text to speak",
        height=180,
        placeholder="Paste your notes or enter a short narration..."
    )

    lang = st.selectbox(
        "Language",
        [
            "English",
            "Tamil",
            "Hindi",
            "Spanish",
            "French",
            "German",
            "Japanese"
        ]
    )

    codes = {
        "English": "en",
        "Tamil": "ta",
        "Hindi": "hi",
        "Spanish": "es",
        "French": "fr",
        "German": "de",
        "Japanese": "ja"
    }

    if st.button("🔊 Generate voice", type="primary"):

        if not text.strip():
            st.warning("Enter text to speak first.")

        else:
            try:
                with st.spinner("Preparing audio..."):
                    audio = make_speech(text, codes[lang])

                st.audio(audio, format="audio/mp3")

                st.download_button(
                    "⬇️ Download MP3",
                    audio,
                    file_name="nexus_voice.mp3",
                    mime="audio/mpeg"
                )

            except Exception as e:
                st.error(str(e))

    st.caption(
        "Voice uses gTTS and requires an internet connection. "
        "Voice availability and pronunciation vary by language."
    )


# ============================================================
# VIDEO PROMPT LAB
# ============================================================

elif page == "🎬 Video Prompt Lab":

    header(
        "Video Prompt Lab",
        "Create production-ready video prompts and discover "
        "learning videos. Direct video rendering depends on a "
        "separate supported video-generation service."
    )

    idea = st.text_area(
        "What video do you want to create?",
        height=120,
        placeholder="A 10-second vertical explainer about neural networks..."
    )

    ratio = st.selectbox(
        "Format",
        ["9:16 vertical", "16:9 landscape", "1:1 square"]
    )

    if st.button("✨ Build video prompt", type="primary"):

        if not idea.strip():
            st.warning("Describe your video idea first.")

        else:
            try:
                prompt_result = run_text(
                    f"""
                    Create a concise video-generation prompt for this idea:
                    {idea}

                    Format: {ratio}.

                    Include subject, setting, camera movement, lighting,
                    action, pacing, style, and a negative prompt.
                    Keep character consistency explicit.
                    """,
                    "You are an expert video prompt designer. "
                    "Return a ready-to-copy prompt and a separate negative prompt.",
                    0.7,
                    700
                )

                show_answer(
                    prompt_result,
                    "nexus_video_prompt.txt"
                )

                st.link_button(
                    "Open Google Flow",
                    "https://labs.google/fx/tools/flow"
                )

            except Exception as e:
                st.error(str(e))


# ============================================================
# LEARN & EXPLORE
# ============================================================

elif page == "📚 Learn & Explore":

    header(
        "Learn & Explore",
        "Find focused tutorials to understand Generative AI, NLP, "
        "prompt engineering and practical Python workflows."
    )

    topic = st.selectbox(
        "Learning topic",
        [
            "Generative AI basics",
            "Prompt engineering",
            "Tokenization BPE WordPiece SentencePiece",
            "Transformer architecture self attention",
            "Build a Streamlit Gemini app",
            "Python for AI beginners",
            "Text to image generation with Gemini"
        ]
    )

    st.markdown(
        f"""
        <div class="nexus-card">
            <small>LEARNING PATH</small>
            <h3>{topic}</h3>
            <p>
                Start with a short introduction, follow a hands-on
                walkthrough, then build a mini project to reinforce
                the concept.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.link_button(
        "▶ Find beginner-friendly videos on YouTube",
        "https://www.youtube.com/results?search_query="
        + quote_plus(topic + " tutorial for beginners")
    )

    st.link_button(
        "📘 Explore Google AI documentation",
        "https://ai.google.dev/gemini-api/docs"
    )

    st.link_button(
        "🧪 Explore Hugging Face course",
        "https://huggingface.co/learn/nlp-course/chapter1/1"
    )


# ============================================================
# REASONING LAB
# ============================================================

elif page == "🧠 Reasoning Lab":

    header(
        "Reasoning & Evaluation",
        "Ask NEXUS to solve a task with a clear explanation, "
        "then evaluate the quality of its answer."
    )

    task = st.text_area(
        "Problem or question",
        height=150
    )

    style = st.selectbox(
        "Output style",
        [
            "Step-by-step explanation",
            "Concise solution",
            "Teach me like a beginner",
            "Compare multiple approaches"
        ]
    )

    if st.button("🧠 Analyse task", type="primary"):

        if task.strip():

            try:
                result = run_text(
                    f"""
                    Solve this task.

                    Style: {style}.

                    Give a clear, checkable explanation,
                    assumptions, and final answer.

                    Do not reveal private chain-of-thought;
                    provide a concise rationale instead.

                    {task}
                    """
                )

                show_answer(
                    result,
                    "nexus_reasoning.txt"
                )

            except Exception as e:
                st.error(str(e))

        else:
            st.warning("Enter a task first.")

    st.divider()

    st.caption(
        "Evaluation checklist: relevance · correctness · "
        "clarity · completeness · actionability"
    )


# ============================================================
# MY LIBRARY
# ============================================================

elif page == "🗂️ My Library":

    header(
        "My Library",
        "Your current-session outputs. Download individual work "
        "or export your session notes before closing the app."
    )

    if not st.session_state.history:
        st.info(
            "Your generated text and image activity will appear here."
        )

    for item in reversed(st.session_state.history):

        with st.expander(
            f"{item['kind'].upper()} · {item['title']}"
        ):
            st.write(item["content"])

    export = "\n\n".join(
        f"[{item['kind'].upper()}] {item['title']}\n{item['content']}"
        for item in st.session_state.history
    )

    if export:
        st.download_button(
            "⬇️ Export session history",
            export,
            file_name="nexus_session_history.txt",
            mime="text/plain"
        )


# ============================================================
# FOOTER
# ============================================================

st.markdown("""
<hr style="border-color:#49345F;margin-top:3rem">

<center>
    <small style="color:#9D8BB6">
        NEXUS AI STUDIO · Learn • Create • Experiment • Build responsibly
    </small>
</center>
""", unsafe_allow_html=True)