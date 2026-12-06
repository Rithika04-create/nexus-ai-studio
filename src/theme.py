import streamlit as st


# ============================================================
# NEXUS AI STUDIO THEME
# ============================================================

def apply_nexus_theme():

    st.markdown("""
    <style>

    :root {
        --violet: #8B5CF6;
        --pink: #FF3155;
        --green: #39FF88;
        --cyan: #00E5FF;
    }

    /* MAIN BACKGROUND */

    .stApp {
        background:
            radial-gradient(ellipse at 8% 12%, rgba(139,92,246,.25), transparent 35%),
            radial-gradient(ellipse at 92% 18%, rgba(255,49,85,.18), transparent 35%),
            radial-gradient(ellipse at 50% 95%, rgba(0,229,255,.12), transparent 40%),
            #08070D;
        color: #F5F0FF;
    }

    [data-testid="stMain"] {
        background: transparent;
    }

    /* SIDEBAR */

    [data-testid="stSidebar"] {
        background:
            radial-gradient(circle at 10% 5%, rgba(139,92,246,.22), transparent 35%),
            linear-gradient(160deg, #211333, #10101C, #24101D) !important;
        border-right: 1px solid rgba(139,92,246,.5);
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: white !important;
    }

    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label {
        color: #EDE7FF;
    }

    /* HEADINGS */

    h1, h2, h3 {
        color: #F7F1FF !important;
    }

    /* BUTTONS */

    .stButton > button,
    .stDownloadButton > button {
        background: linear-gradient(110deg, #8B5CF6, #FF3155);
        color: white;
        border: 1px solid rgba(210,180,255,.55);
        border-radius: 12px;
        font-weight: 750;
        transition: .25s ease;
    }

    .stButton > button:hover,
    .stDownloadButton > button:hover {
        border-color: var(--green);
        box-shadow: 0 0 20px rgba(57,255,136,.3);
        transform: translateY(-2px);
    }

    /* INPUTS */

    .stTextInput input,
    .stTextArea textarea,
    .stSelectbox [data-baseweb="select"] {
        background: #171323 !important;
        color: white !important;
        border: 1px solid rgba(139,92,246,.5) !important;
        border-radius: 10px !important;
    }

    /* METRICS */

    [data-testid="stMetric"] {
        background: linear-gradient(145deg, #25183B, #191323);
        border: 1px solid #7655A2;
        border-radius: 16px;
        padding: 15px;
    }

    [data-testid="stMetricValue"] {
        color: var(--green) !important;
    }

    /* =====================================================
       NEXI ROBOT
       ===================================================== */

    .nexi-stage {
        text-align: center;
        padding: 18px 10px;
        margin: 15px 0;
        border: 1px solid rgba(139,92,246,.55);
        border-radius: 20px;
        background:
            radial-gradient(circle at 50% 25%, rgba(0,229,255,.18), transparent 55%),
            linear-gradient(145deg, rgba(139,92,246,.20), rgba(255,49,85,.10), #0B0A16);
        box-shadow: 0 0 22px rgba(139,92,246,.18);
    }
    .nexi-robot {
    width: 130px !important;
    height: 145px !important;
    position: relative !important;
    display: block !important;
    margin: 0 auto 8px !important;
    animation: nexi-float 3s ease-in-out infinite;
    filter: drop-shadow(0 0 13px rgba(0,229,255,.4));
    visibility: visible !important;
    opacity: 1 !important;
}

    /* HEAD */

    .nexi-head {
        position: absolute;
        width: 88px;
        height: 68px;
        left: 21px;
        top: 5px;
        border-radius: 28px;
        background: linear-gradient(145deg, #FFFFFF, #B9C8E8, #7888B5);
        border: 2px solid #DDF7FF;
        box-shadow: 0 0 22px rgba(0,229,255,.5);
        z-index: 2;
    }

    /* FACE */
    .nexi-screen {
    position: absolute !important;
    inset: 9px !important;
    width: auto;
    height: auto;
    border-radius: 20px;
    background: linear-gradient(145deg, #071426, #101B3B);
    display: flex !important;
    justify-content: center;
    align-items: center;
    gap: 19px;
    z-index: 3;
    box-sizing: border-box;
}

    .nexi-eye {
        width: 10px;
        height: 14px;
        border-radius: 50%;
        background: #00E5FF;
        box-shadow: 0 0 12px #00E5FF;
        animation: nexi-blink 4s infinite;
    }

    .nexi-mouth {
    position: absolute;
    width: 17px;
    height: 8px;
    left: 50%;
    bottom: 7px;
    transform: translateX(-50%);
    border-bottom: 2px solid #39FF88;
    border-radius: 50%;
}

    /* EARS */

    .nexi-ear {
        position: absolute;
        width: 12px;
        height: 25px;
        top: 25px;
        border-radius: 8px;
        background: linear-gradient(#00E5FF, #8B5CF6);
    }

    .nexi-ear.left {
        left: 12px;
    }

    .nexi-ear.right {
        right: 12px;
    }

    /* BODY */

    .nexi-body {
        position: absolute;
        width: 55px;
        height: 48px;
        left: 37px;
        top: 78px;
        border-radius: 17px 17px 22px 22px;
        background: linear-gradient(145deg, #F4F7FF, #A8B8DF);
        box-shadow: 0 0 15px rgba(0,229,255,.3);
    }

    .nexi-core {
        position: absolute;
        width: 16px;
        height: 16px;
        left: 18px;
        top: 13px;
        border-radius: 50%;
        background: #39FF88;
        box-shadow: 0 0 15px #39FF88;
    }

    /* ARMS */

    .nexi-arm {
        position: absolute;
        width: 31px;
        height: 10px;
        top: 88px;
        border-radius: 10px;
        background: linear-gradient(90deg, #B8C9E8, #00E5FF);
    }

    .nexi-arm.left {
        left: 3px;
        transform: rotate(35deg);
    }

    .nexi-arm.right {
        right: 3px;
        transform: rotate(-35deg);
        transform-origin: left center;
        animation: nexi-wave 1.5s ease-in-out infinite;
    }

    .nexi-hand {
        position: absolute;
        width: 13px;
        height: 13px;
        right: -6px;
        top: -2px;
        border-radius: 50%;
        background: #39FF88;
        box-shadow: 0 0 12px #39FF88;
    }

    /* NAME AND CAPTION */

    .nexi-name {
        color: #39FF88;
        font-size: 16px;
        font-weight: 900;
        letter-spacing: 3px;
    }

    .nexi-caption {
        color: #00E5FF;
        font-size: 10px;
        font-weight: 800;
        letter-spacing: 1.5px;
    }

    /* MESSAGE */

    .nexi-message {
        margin-top: 12px;
        padding: 11px;
        border-radius: 12px;
        background: rgba(139,92,246,.17);
        color: #F5EFFF;
        font-size: 12px;
        line-height: 1.6;
        text-align: left;
        border: 1px solid rgba(139,92,246,.35);
    }

    /* ANIMATIONS */

    @keyframes nexi-float {
        0%, 100% {
            transform: translateY(0);
        }
        50% {
            transform: translateY(-8px);
        }
    }

    @keyframes nexi-blink {
        0%, 45%, 49%, 100% {
            transform: scaleY(1);
        }
        47% {
            transform: scaleY(.12);
        }
    }

    @keyframes nexi-wave {
        0%, 100% {
            transform: rotate(-35deg);
        }
        50% {
            transform: rotate(-65deg);
        }
    }

    </style>
    """, unsafe_allow_html=True)


# ============================================================
# NEXI ROBOT RENDER FUNCTION
# ============================================================

def render_nexi_robot(message="Hi! I'm NEXI. Let's learn together!"):

    safe_message = (
        str(message)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&#39;")
    )

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <style>
        * {{ box-sizing: border-box; }}

        body {{
            margin: 0;
            background: transparent;
            font-family: Arial, sans-serif;
        }}

        .stage {{
            text-align: center;
            padding: 15px 8px;
            border: 1px solid #8B5CF6;
            border-radius: 20px;
            background:
                radial-gradient(circle at 50% 25%,
                #00E5FF33, transparent 55%),
                linear-gradient(145deg,#30204B,#171323,#261326);
            overflow: hidden;
        }}

        .robot {{
            width: 130px;
            height: 145px;
            position: relative;
            margin: 0 auto;
            animation: float 3s ease-in-out infinite;
            filter: drop-shadow(0 0 12px #00E5FF88);
        }}

        .head {{
            position: absolute;
            width: 88px;
            height: 68px;
            left: 21px;
            top: 5px;
            border-radius: 27px;
            background: linear-gradient(145deg,#fff,#B9C8E8,#7888B5);
            border: 2px solid #DDF7FF;
            z-index: 2;
        }}

        .face {{
            position: absolute;
            inset: 9px;
            border-radius: 19px;
            background: linear-gradient(145deg,#071426,#101B3B);
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 19px;
        }}

        .eye {{
            width: 10px;
            height: 14px;
            border-radius: 50%;
            background: #00E5FF;
            box-shadow: 0 0 12px #00E5FF;
            animation: blink 4s infinite;
        }}

        .mouth {{
            position: absolute;
            width: 17px;
            height: 8px;
            left: 25px;
            bottom: 7px;
            border-bottom: 2px solid #39FF88;
            border-radius: 50%;
        }}

        .ear {{
            position: absolute;
            width: 12px;
            height: 25px;
            top: 25px;
            border-radius: 8px;
            background: linear-gradient(#00E5FF,#8B5CF6);
        }}

        .ear.left {{ left: 12px; }}
        .ear.right {{ right: 12px; }}

        .body {{
            position: absolute;
            width: 55px;
            height: 48px;
            left: 37px;
            top: 78px;
            border-radius: 17px 17px 22px 22px;
            background: linear-gradient(145deg,#F4F7FF,#A8B8DF);
        }}

        .core {{
            position: absolute;
            width: 16px;
            height: 16px;
            left: 18px;
            top: 13px;
            border-radius: 50%;
            background: #39FF88;
            box-shadow: 0 0 15px #39FF88;
        }}

        .arm {{
            position: absolute;
            width: 11px;
            height: 32px;
            top: 82px;
            border-radius: 10px;
            background: linear-gradient(#EAF5FF,#00E5FF);
            transform-origin: top center;
        }}

        .arm.left {{
            left: 24px;
            transform: rotate(35deg);
        }}

        .arm.right {{
            right: 19px;
            transform: rotate(-45deg);
            animation: wave 1.5s infinite ease-in-out;
        }}

        .hand {{
            position: absolute;
            width: 13px;
            height: 13px;
            bottom: -5px;
            right: -3px;
            border-radius: 50%;
            background: #39FF88;
            box-shadow: 0 0 12px #39FF88;
        }}

        .name {{
            color: #39FF88;
            font-size: 18px;
            font-weight: 900;
            letter-spacing: 4px;
        }}

        .caption {{
            color: #00E5FF;
            font-size: 10px;
            font-weight: bold;
            letter-spacing: 1px;
            margin-top: 3px;
        }}

        .message {{
            margin-top: 12px;
            padding: 10px;
            border-radius: 12px;
            background: #8B5CF633;
            border: 1px solid #8B5CF655;
            color: white;
            font-size: 12px;
            line-height: 1.5;
            text-align: left;
        }}

        @keyframes float {{
            0%,100% {{ transform: translateY(0); }}
            50% {{ transform: translateY(-8px); }}
        }}

        @keyframes blink {{
            0%,45%,49%,100% {{ transform: scaleY(1); }}
            47% {{ transform: scaleY(.12); }}
        }}

        @keyframes wave {{
            0%,100% {{ transform: rotate(-45deg); }}
            50% {{ transform: rotate(-75deg); }}
        }}
    </style>
    </head>

    <body>
        <div class="stage">
            <div class="robot">
                <div class="ear left"></div>
                <div class="ear right"></div>

                <div class="head">
                    <div class="face">
                        <span class="eye"></span>
                        <span class="eye"></span>
                        <span class="mouth"></span>
                    </div>
                </div>

                <div class="arm left"></div>
                <div class="arm right">
                    <span class="hand"></span>
                </div>

                <div class="body">
                    <div class="core"></div>
                </div>
            </div>

            <div class="name">NEXI</div>
            <div class="caption">YOUR MINI AI STUDY ROBOT ✦</div>
            <div class="message">{safe_message}</div>
        </div>
    </body>
    </html>
    """

    st.components.v1.html(
        html,
        height=255,
        scrolling=False
    )