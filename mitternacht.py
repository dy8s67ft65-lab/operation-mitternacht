
import streamlit as st
import streamlit.components.v1 as components

# ==========================================
# EINSTELLUNGEN
# ==========================================

st.set_page_config(
    page_title="OPERATION: MITTERNACHT",
    page_icon="🎄",
    layout="centered"
)

RICHTIGER_CODE = "6437"


# ==========================================
# SPIELZUSTAND
# ==========================================

if "mission_gestartet" not in st.session_state:
    st.session_state.mission_gestartet = False

if "meldung" not in st.session_state:
    st.session_state.meldung = ""


# ==========================================
# DESIGN
# ==========================================

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(
            circle at 50% 0%,
            #243d60 0%,
            #101e35 48%,
            #081323 100%
        );
    color: white;
}

header[data-testid="stHeader"] {
    background: transparent;
}

h1, h2, h3, p, label {
    color: white !important;
}

.haupttitel {
    text-align: center;
    font-size: clamp(30px, 7vw, 48px);
    font-weight: 900;
    letter-spacing: 2px;
    color: #f7d98b;
    text-shadow: 0 0 20px #d89c45;
    margin-bottom: 5px;
}

.untertitel {
    text-align: center;
    color: #b8d7f4;
    font-size: 15px;
    letter-spacing: 3px;
    margin-bottom: 35px;
}

.status {
    text-align: center;
    color: #80e6b4;
    font-weight: bold;
    letter-spacing: 2px;
    padding: 12px;
    border: 1px solid #347e69;
    border-radius: 12px;
    background: #15382f;
    margin-bottom: 20px;
}

.hinweis {
    text-align: center;
    color: #b8c9dc;
    font-size: 14px;
    margin-top: 15px;
}

/* Eingabefeld */

div[data-testid="stTextInput"] input {
    text-align: center;
    font-size: 30px;
    letter-spacing: 12px;
    font-weight: bold;
    background: #142944;
    color: white;
    border: 2px solid #d5ad61;
    border-radius: 12px;
    height: 65px;
}

div[data-testid="stTextInput"] label {
    text-align: center;
    width: 100%;
    font-size: 16px;
}

/* Bestätigungsbutton */

div[data-testid="stFormSubmitButton"] button {
    width: 100%;
    min-height: 55px;
    background: linear-gradient(90deg, #b47b30, #f3d48b) !important;
    color: #15243b !important;
    border: 2px solid #f3d48b !important;
    border-radius: 12px !important;
    font-weight: 900 !important;
    font-size: 17px !important;
}

div[data-testid="stFormSubmitButton"] button p {
    color: #15243b !important;
    font-weight: 900 !important;
}

div[data-testid="stFormSubmitButton"] button:hover {
    background: #ffe6a5 !important;
    color: #15243b !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# STARTKONSOLE
# ==========================================

if not st.session_state.mission_gestartet:

    st.markdown(
        '<div class="haupttitel">'
        'OPERATION:<br>MITTERNACHT'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="untertitel">'
        'NORDPOL · STARTZENTRALE'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="status">'
        '● SICHERHEITSSYSTEM ONLINE'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        "<h3 style='text-align:center;'>🎄</h3>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center;'>"
        "Der Schlitten wartet auf die Freigabe.<br>"
        "Bitte gebt den rekonstruierten Sicherheitscode ein."
        "</p>",
        unsafe_allow_html=True
    )

    st.write("")

    with st.form("startformular"):

        eingegebener_code = st.text_input(
            "VIERSTELLIGEN SICHERHEITSCODE EINGEBEN",
            max_chars=4,
            placeholder="_ _ _ _"
        )

        bestaetigen = st.form_submit_button(
            "🔓 CODE BESTÄTIGEN"
        )

    # Code überprüfen

    if bestaetigen:

        if eingegebener_code.strip() == RICHTIGER_CODE:

            st.session_state.mission_gestartet = True
            st.session_state.meldung = ""

            st.rerun()

        else:

            st.session_state.meldung = (
                "FALSCHER CODE – ZUGRIFF VERWEIGERT!"
            )

    # Rote Fehlermeldung

    if st.session_state.meldung:

        st.markdown(
            f"""
            <div style="
                background-color: #54212b;
                border: 2px solid #e66b78;
                border-radius: 12px;
                padding: 16px;
                color: #ffffff;
                text-align: center;
                font-weight: bold;
                margin-top: 15px;
                font-size: 15px;
            ">
                ⚠️ {st.session_state.meldung}
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown(
        '<div class="hinweis">'
        'GEHEIME WEIHNACHTSMISSION · '
        'ZUGRIFF NUR FÜR BEFUGTE'
        '</div>',
        unsafe_allow_html=True
    )


# ==========================================
# SCHLITTENSTART
# ==========================================

else:

    st.markdown(
        '<div class="haupttitel">'
        'SICHERHEITSFREIGABE'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="status">'
        '✓ CODE AKZEPTIERT · SYSTEM FREIGEGEBEN'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center;'>"
        "Alle Systeme sind bereit.<br>"
        "Der Schlitten startet in wenigen Sekunden!"
        "</p>",
        unsafe_allow_html=True
    )

    # ======================================
    # ANIMATION
    # ======================================

    components.html("""
    <!DOCTYPE html>
    <html>

    <head>

    <meta name="viewport"
          content="width=device-width, initial-scale=1.0">

    <style>

    * {
        box-sizing: border-box;
    }

    body {
        margin: 0;
        overflow: hidden;
        font-family: Arial, sans-serif;
        background: linear-gradient(#07162d, #18385b);
        color: white;
    }

    .scene {
        position: relative;
        width: 100%;
        height: 530px;
        overflow: hidden;
        border: 1px solid #557da5;
        border-radius: 18px;
        background:
            radial-gradient(
                circle at 50% 30%,
                #294e76,
                #07162d 75%
            );
    }

    .stars {
        position: absolute;
        inset: 0;
        background-image:
            radial-gradient(white 1px, transparent 1px),
            radial-gradient(#b8dfff 1px, transparent 1px);
        background-size: 47px 47px, 83px 83px;
        background-position: 0 0, 20px 30px;
        animation: twinkle 2s infinite alternate;
    }

    @keyframes twinkle {
        from { opacity: 0.4; }
        to { opacity: 1; }
    }

    .snow {
        position: absolute;
        inset: 0;
        background-image:
            radial-gradient(white 2px, transparent 3px);
        background-size: 35px 45px;
        animation: snowfall 5s linear infinite;
        opacity: 0.65;
    }

    @keyframes snowfall {
        from { background-position: 0 0; }
        to { background-position: 35px 250px; }
    }

    .headline {
        position: absolute;
        top: 35px;
        width: 100%;
        text-align: center;
        color: #f7d98b;
        font-size: clamp(20px, 5vw, 28px);
        font-weight: bold;
        letter-spacing: 2px;
    }

    .countdown {
        position: absolute;
        top: 42%;
        width: 100%;
        text-align: center;
        font-size: 100px;
        font-weight: bold;
        color: #ffdc8c;
        text-shadow: 0 0 30px #f4b94f;
    }

    .message {
        position: absolute;
        bottom: 45px;
        width: 100%;
        text-align: center;
        font-size: 15px;
        letter-spacing: 2px;
        color: #c6e7ff;
        padding: 0 10px;
    }

    .sleigh {
        position: absolute;
        left: -230px;
        top: 55%;
        font-size: clamp(65px, 17vw, 105px);
        white-space: nowrap;
        opacity: 0;
        transform: rotate(-8deg);
    }

    .sleigh.fly {
        opacity: 1;
        animation: fly 5s ease-in-out forwards;
    }

    @keyframes fly {
        0% {
            left: -230px;
            top: 65%;
            transform: rotate(-8deg) scale(0.7);
        }

        35% {
            top: 50%;
            transform: rotate(-3deg) scale(0.9);
        }

        100% {
            left: 115%;
            top: 5%;
            transform: rotate(-15deg) scale(1.1);
        }
    }

    .final {
        position: absolute;
        top: 43%;
        width: 100%;
        text-align: center;
        font-size: clamp(23px, 6vw, 36px);
        font-weight: bold;
        color: #ffdc8c;
        text-shadow: 0 0 25px #e6a83c;
        opacity: 0;
    }

    .final.show {
        opacity: 1;
        transition: opacity 1s;
    }

    </style>

    </head>

    <body>

    <div class="scene">

        <div class="stars"></div>
        <div class="snow"></div>

        <div class="headline" id="headline">
            STARTSEQUENZ AKTIVIERT
        </div>

        <div class="countdown" id="countdown">
            5
        </div>

        <div class="sleigh" id="sleigh">
            🦌 🛷 🎅
        </div>

        <div class="final" id="final">
            MISSION ERFOLGREICH!<br>
            🎄 FROHE WEIHNACHTEN! 🎄
        </div>

        <div class="message" id="message">
            START IN 5 SEKUNDEN
        </div>

    </div>

    <script>

    let zahl = 5;

    const countdown =
        document.getElementById("countdown");

    const sleigh =
        document.getElementById("sleigh");

    const message =
        document.getElementById("message");

    const finalText =
        document.getElementById("final");

    const headline =
        document.getElementById("headline");

    const timer = setInterval(function() {

        zahl--;

        if (zahl > 0) {

            countdown.textContent = zahl;

            message.textContent =
                "START IN " + zahl + " SEKUNDEN";

        } else {

            clearInterval(timer);

            countdown.style.display = "none";

            headline.textContent = "FROHE WEIHNACHTEN!";

            message.textContent =
                "DER SCHLITTEN HEBT AB!";

            sleigh.classList.add("fly");

            setTimeout(function() {

                finalText.classList.add("show");

                message.textContent =
                    "MISSION ABGESCHLOSSEN";

            }, 5000);

        }

    }, 1000);

    </script>

    </body>
    </html>
    """, height=550, scrolling=False)

    # ======================================
    # GRÜNE ERFOLGSMELDUNG
    # ======================================

    st.markdown("""
    <div style="
        background-color: #153f32;
        border: 2px solid #42b889;
        border-radius: 12px;
        padding: 16px;
        color: #ffffff;
        text-align: center;
        font-weight: bold;
        margin-top: 15px;
        font-size: 16px;
    ">
        🎅 DER WEIHNACHTSABEND IST GERETTET!
    </div>
    """, unsafe_allow_html=True)
