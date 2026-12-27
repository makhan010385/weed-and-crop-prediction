import hashlib
import json
from datetime import datetime
from pathlib import Path

import numpy as np
import streamlit as st
from PIL import Image

from weed_info import (
    WEEDS,
    CROPS_INFO,
    GENERIC_WEED,
    GENERIC_CROP,
    HERBICIDE_SAFETY,
    DISCLAIMER,
)

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Crop & Weed AI",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASE_DIR = Path(__file__).resolve().parent

CROPS = ["Common wheat", "Maize", "Sugar beet"]

# Inference engines: TensorFlow preferred, pure-NumPy fallback
tf = None
try:
    import tensorflow as tf
    ENGINE = "tensorflow"
except ImportError:
    try:
        from numpy_engine import NumpyCNN
        ENGINE = "numpy"
    except ImportError:
        ENGINE = None

try:
    import plotly.express as px
    PLOTLY_AVAILABLE = True
except ImportError:
    PLOTLY_AVAILABLE = False


# ---------------- CUSTOM THEME ----------------

st.markdown("""
<style>
.stApp { background-color: #f4f8f3; }

.block-container {
    max-width: 1150px;
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

h1, h2, h3 { color: #174d2b; }

.hero {
    background: linear-gradient(120deg, #14532d 0%, #1d7a43 55%, #34a853 100%);
    border-radius: 18px;
    padding: 2.2rem 2.4rem 1.8rem;
    color: #ffffff;
    margin-bottom: 1.4rem;
    box-shadow: 0 8px 24px rgba(20, 83, 45, 0.25);
}
.hero h1 { color: #ffffff; margin: 0; font-size: 2.3rem; }
.hero p  { color: #d9f0e2; margin: 0.4rem 0 1rem; font-size: 1.05rem; }
.hero-chip {
    display: inline-block;
    background: rgba(255, 255, 255, 0.15);
    border: 1px solid rgba(255, 255, 255, 0.35);
    color: #ffffff;
    border-radius: 999px;
    padding: 0.25rem 0.9rem;
    font-size: 0.85rem;
    margin-right: 0.5rem;
}

.badge {
    display: inline-block;
    border-radius: 999px;
    padding: 0.35rem 1.1rem;
    font-weight: 700;
    font-size: 0.95rem;
    letter-spacing: 0.4px;
}
.badge-crop { background: #dcfce7; color: #14532d; border: 1px solid #86efac; }
.badge-weed { background: #fee2e2; color: #7f1d1d; border: 1px solid #fca5a5; }
.badge-warn { background: #fef3c7; color: #78350f; border: 1px solid #fcd34d; }

.species-name { font-size: 1.9rem; font-weight: 800; color: #174d2b; margin: 0.3rem 0 0; }
.species-sub  { color: #64748b; margin-top: 0; }

div.stButton > button {
    background: linear-gradient(120deg, #1d7a43, #34a853);
    color: white;
    border-radius: 12px;
    border: none;
    font-weight: 700;
    min-height: 48px;
}
div.stButton > button:hover {
    background: linear-gradient(120deg, #14532d, #1d7a43);
    color: white;
}

section[data-testid="stFileUploader"] {
    background: #ffffff;
    padding: 10px;
    border-radius: 14px;
    border: 1px dashed #9dc5a8;
}

[data-testid="stMetricValue"] { color: #174d2b; }

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #f0f7ef 0%, #e6f1e4 100%);
}
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 { color: #14532d; }
</style>
""", unsafe_allow_html=True)


# ---------------- LOAD MODELS ----------------

@st.cache_resource
def load_models():
    if ENGINE == "tensorflow":
        species_model = tf.keras.models.load_model(BASE_DIR / "species_model.keras")
        validation_model = tf.keras.models.load_model(BASE_DIR / "validation_model.keras")
    else:
        species_model = NumpyCNN(BASE_DIR / "species_model.keras")
        validation_model = NumpyCNN(BASE_DIR / "validation_model.keras")
    return species_model, validation_model


@st.cache_data
def load_class_names():
    with open(BASE_DIR / "species_class_names.json", "r") as f:
        return json.load(f)


species_model = validation_model = None
models_error = None

# Class names come from JSON and do not need TensorFlow.
try:
    class_names = load_class_names()
except Exception:
    class_names = []

if ENGINE is None:
    models_error = (
        "No inference engine available. Install `tensorflow` "
        "or `h5py` (NumPy fallback). Run `pip install -r requirements.txt`."
    )
else:
    try:
        species_model, validation_model = load_models()
    except Exception as exc:
        models_error = f"Could not load model files: {exc}"

models_ready = species_model is not None and validation_model is not None


# ---------------- HELPERS ----------------

def preprocess(image):
    img = image.resize((64, 64))
    return np.expand_dims(np.array(img, dtype=np.float32), axis=0)


def predict_plant(image):
    prediction = species_model.predict(preprocess(image), verbose=0)[0]
    idx = int(np.argmax(prediction))
    return class_names[idx], float(prediction[idx]), prediction


def check_plant(image):
    return float(validation_model.predict(preprocess(image), verbose=0)[0][0])


def show_list(title, items):
    st.markdown(f"**{title}**")
    for item in items:
        st.markdown(f"- {item}")


def risk_badge(risk):
    colors = {"High": "#dc2626", "Medium": "#d97706", "Low": "#16a34a"}
    color = colors.get(risk, "#64748b")
    return (f'<span style="background:{color};color:#fff;border-radius:999px;'
            f'padding:2px 12px;font-size:0.8rem;font-weight:700;">{risk} RISK</span>')


def show_weed_details(species):
    info = WEEDS.get(species)
    if info is None:
        st.info("Species-specific details are not available. General weed guidance:")
        show_list("🛡️ Precautions", GENERIC_WEED["precautions"])
        show_list("🧰 Control Methods", GENERIC_WEED["control"])
        return

    st.markdown(
        f'### {info["common_name"]} &nbsp; {risk_badge(info["risk"])}',
        unsafe_allow_html=True,
    )
    st.caption(f'**{info["hindi_name"]}** · *{info["scientific_name"]}*')
    st.write(info["description"])
    st.warning("⚠️ " + info["health_hazard"])

    col1, col2 = st.columns(2)
    with col1:
        show_list("🛡️ Precautions", info["precautions"])
    with col2:
        show_list("🧰 Control Methods", info["control"])


def show_crop_details(species):
    info = CROPS_INFO.get(species)
    st.success(f"✅ **{species}** identified as a crop.")
    if info is None:
        show_list("🛡️ Crop Precautions", GENERIC_CROP["precautions"])
        return
    st.caption(f'**{info["hindi_name"]}** · *{info["scientific_name"]}* · Season: {info["season"]}')
    show_list("🌾 Crop Care Tips", info["tips"])
    show_list("🛡️ Crop Precautions", GENERIC_CROP["precautions"])


def scores_chart(prediction):
    names = list(class_names)
    scores = [float(s) * 100 for s in prediction]
    if PLOTLY_AVAILABLE:
        import pandas as pd
        df = pd.DataFrame({"Species": names, "Confidence (%)": scores})
        df = df.sort_values("Confidence (%)")
        colors = ["#1d7a43" if n in CROPS else "#b45309" for n in df["Species"]]
        fig = px.bar(df, x="Confidence (%)", y="Species", orientation="h",
                     text=df["Confidence (%)"].map("{:.1f}%".format))
        fig.update_traces(marker_color=colors, textposition="outside")
        fig.update_layout(height=430, margin=dict(l=10, r=10, t=10, b=10),
                          xaxis_range=[0, max(scores) * 1.25 + 5],
                          plot_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, use_container_width=True)
    else:
        import pandas as pd
        df = pd.DataFrame({"Confidence (%)": scores}, index=names)
        st.bar_chart(df)


def add_history(species, confidence, kind):
    st.session_state.setdefault("history", [])
    st.session_state["history"].insert(0, {
        "Time": datetime.now().strftime("%H:%M:%S"),
        "Species": species,
        "Type": kind,
        "Confidence": f"{confidence * 100:.1f}%",
    })
    st.session_state["history"] = st.session_state["history"][:10]


# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.title("🌿 Crop & Weed AI")
    st.caption("Deep-learning plant identification")

    st.subheader("📌 How it works")
    st.markdown(
        "1. 📤 Upload or capture a plant photo\n"
        "2. 🔍 AI checks it is a real plant\n"
        "3. 🌱 Get species + crop/weed result\n"
        "4. 🛡️ Read safety & control guidance"
    )

    st.subheader("⚙️ Settings")
    confidence_threshold = st.slider(
        "Confidence threshold", 0.30, 0.95, 0.60, 0.05,
        help="Predictions below this confidence are flagged as uncertain."
    )
    plant_gate = st.slider(
        "Plant-check sensitivity", 0.30, 0.90, 0.50, 0.05,
        help="Images scoring below this plant probability are rejected."
    )

    if models_error:
        st.error("⚠️ Models not loaded")
    elif ENGINE == "numpy":
        st.success("✅ Models ready (NumPy engine)")
    else:
        st.success("✅ Models ready")

    with st.expander("🌾 Supported crops"):
        for c in CROPS:
            st.markdown(f"- {c}")
    with st.expander("🌿 Supported weeds"):
        for name in class_names:
            if name not in CROPS:
                st.markdown(f"- {name}")

    st.caption(DISCLAIMER)


# ---------------- HERO HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>🌱 AI Crop & Weed Detection</h1>
    <p>Identify plant species, tell crops from weeds, and get practical field guidance.</p>
    <span class="hero-chip">🧠 CNN Deep Learning</span>
    <span class="hero-chip">🌿 12 Species</span>
    <span class="hero-chip">🔍 2-Stage Plant Check</span>
    <span class="hero-chip">⚡ Instant Results</span>
</div>
""", unsafe_allow_html=True)

if models_error:
    st.error(
        f"**Models could not be loaded.** {models_error}\n\n"
        "Make sure `species_model.keras` and `validation_model.keras` are in the app folder. "
        "Species info and the weed library below still work."
    )


# ---------------- STEP 1: IMAGE INPUT ----------------

with st.container(border=True):
    st.subheader("1️⃣ Provide a plant image")

    input_mode = st.radio(
        "Choose image source",
        ["📁 Upload Image", "📷 Live Camera"],
        horizontal=True,
        label_visibility="collapsed",
    )

    uploaded_image = None
    if input_mode == "📁 Upload Image":
        uploaded_image = st.file_uploader(
            "Choose a plant image (JPG / PNG)",
            type=["jpg", "jpeg", "png"],
            key="plant_uploader",
        )
    else:
        st.caption("Allow camera permission when your browser asks for it.")
        uploaded_image = st.camera_input("Capture plant image", key="plant_camera")


# ---------------- STEP 2: PREVIEW + IDENTIFY ----------------

if uploaded_image is not None:
    image_bytes = uploaded_image.getvalue()
    signature = (input_mode, hashlib.sha256(image_bytes).hexdigest())

    if st.session_state.get("image_signature") != signature:
        st.session_state.pop("result", None)
        st.session_state["image_signature"] = signature

    image = Image.open(uploaded_image).convert("RGB")

    with st.container(border=True):
        st.subheader("2️⃣ Preview & identify")

        col_img, col_action = st.columns([1, 1.2], gap="large")
        with col_img:
            st.image(image, caption="Selected plant image", use_container_width=True)

        with col_action:
            st.markdown("#### Ready for analysis")
            st.write(
                "The AI will first verify the photo contains a plant, "
                "then identify the species and classify it as crop or weed."
            )
            st.markdown("<br>", unsafe_allow_html=True)
            identify = st.button(
                "🔍 Identify Plant",
                use_container_width=True,
                disabled=not models_ready,
            )
            if not models_ready:
                st.caption("⚠️ Identification is disabled until the models load.")

    if identify:
        with st.spinner("Analyzing plant image..."):
            plant_probability = check_plant(image)
            if plant_probability < plant_gate:
                st.session_state["result"] = {"is_plant": False}
                add_history("Not a plant", 0.0, "Rejected")
            else:
                species, confidence, prediction = predict_plant(image)
                st.session_state["result"] = {
                    "is_plant": True,
                    "species": species,
                    "confidence": confidence,
                    "predictions": prediction,
                    "plant_probability": plant_probability,
                }
                add_history(species, confidence,
                            "Crop" if species in CROPS else "Weed")


# ---------------- RESULTS ----------------

result = st.session_state.get("result")

if result is not None and not result.get("is_plant", True):
    with st.container(border=True):
        st.subheader("3️⃣ Results")
        st.markdown(
            '<span class="badge badge-warn">❌ NOT A PLANT</span>',
            unsafe_allow_html=True,
        )
        st.markdown("<br>", unsafe_allow_html=True)
        st.error(
            "This doesn't look like a plant, crop or weed. "
            "Please try a clearer photo of a single plant."
        )

elif result is not None:
    with st.container(border=True):
        st.subheader("3️⃣ Results")

        species = result["species"]
        confidence = result["confidence"]
        prediction = result["predictions"]
        is_crop = species in CROPS

        if confidence < confidence_threshold:
            st.markdown(
                '<span class="badge badge-warn">⚠️ LOW CONFIDENCE</span>',
                unsafe_allow_html=True,
            )
            st.warning(
                f"Best guess is **{species}** at **{confidence * 100:.1f}%** confidence — "
                "below your threshold. Try a clearer, closer photo."
            )
        else:
            badge_class = "badge-crop" if is_crop else "badge-weed"
            badge_text = "🌾 CROP DETECTED" if is_crop else "🌿 WEED DETECTED"
            st.markdown(f'<span class="badge {badge_class}">{badge_text}</span>',
                        unsafe_allow_html=True)

        col_res, col_conf = st.columns([1.4, 1], gap="large")
        with col_res:
            st.markdown(f'<p class="species-name">{species}</p>', unsafe_allow_html=True)
            st.markdown('<p class="species-sub">Predicted species</p>', unsafe_allow_html=True)
        with col_conf:
            st.metric("Confidence", f"{confidence * 100:.1f}%")
            st.progress(confidence)

    # ---- Detail tabs ----
    with st.container(border=True):
        tab_info, tab_scores, tab_safety, tab_history = st.tabs(
            ["📋 Guidance", "📊 All Scores", "🧪 Herbicide Safety", "🕘 History"]
        )

        with tab_info:
            if is_crop:
                show_crop_details(species)
            else:
                show_weed_details(species)

        with tab_scores:
            st.caption("Model confidence across all 12 classes "
                       "(green = crops, amber = weeds)")
            scores_chart(prediction)

        with tab_safety:
            for tip in HERBICIDE_SAFETY:
                st.markdown(f"- {tip}")
            st.caption(DISCLAIMER)

        with tab_history:
            history = st.session_state.get("history", [])
            if history:
                st.dataframe(history, use_container_width=True, hide_index=True)
            else:
                st.info("No predictions yet in this session.")


# ---------------- WEED LIBRARY ----------------

with st.expander("📚 Weed Library — browse known weed species"):
    weed_names = sorted(WEEDS.keys())
    selected = st.selectbox("Select a weed to learn more", weed_names)
    if selected:
        info = WEEDS[selected]
        st.markdown(
            f'**{info["common_name"]}** · {info["hindi_name"]} · '
            f'*{info["scientific_name"]}* · {risk_badge(info["risk"])}',
            unsafe_allow_html=True,
        )
        st.write(info["description"])
        st.warning("⚠️ " + info["health_hazard"])
        c1, c2 = st.columns(2)
        with c1:
            show_list("🛡️ Precautions", info["precautions"])
        with c2:
            show_list("🧰 Control Methods", info["control"])


# ---------------- FOOTER ----------------

st.divider()
f1, f2 = st.columns(2)
with f1:
    st.caption("🌱 Smart Plant Identification & Weed Management")
with f2:
    st.caption("Identify plants. Understand weeds. Protect crops.")

# py -3.12 -m streamlit run app.py
