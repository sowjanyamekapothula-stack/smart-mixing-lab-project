import streamlit as st
import math
import time

st.set_page_config(page_title="Smart Water Jug Solver", layout="centered")

# SESSION STATE
if "page" not in st.session_state:
    st.session_state.page = "input"

# 🔥 BACKGROUND (UNCHANGED)
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background-image: url("https://images.unsplash.com/photo-1532094349884-543bc11b234d?auto=format&fit=crop&w=1600&q=80");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
}

[data-testid="stAppViewContainer"]::before {
    content: "";
    position: fixed;
    width: 100%;
    height: 100%;
    background: rgba(0,0,0,0.75);
    z-index: 0;
}

.main { position: relative; z-index: 1; }

/* 🧪 TITLE */
.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #ffd54f;
    text-shadow: 0px 0px 12px rgba(255, 213, 79, 0.9);
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #e0e0e0;
    margin-bottom: 25px;
}

/* Glass Box */
.box {
    background:#111;
    backdrop-filter: blur(10px);
    padding: 18px;
    border-radius: 12px;
    text-align: center;
    font-size: 18px;
    font-weight: 500;
    color:white;
    margin-bottom: 25px;
}

/* 💛 Labels */
label, [data-testid="stWidgetLabel"] {
    color: #ffd54f !important;
    font-size: 18px !important;
    font-weight: 600 !important;
    letter-spacing: 0.5px;
    text-shadow: 0px 0px 8px rgba(255, 213, 79, 0.6);
}

/* Inputs */
.stNumberInput > div > div > input {
    background-color: #1e1e1e;
    color: white;
    border-radius: 10px;
}

/* Buttons */
.stButton>button {
    background: linear-gradient(to right, #ff9966, #ff5e62);
    color: white;
    border-radius: 10px;
    font-size: 16px;
    font-weight: bold;
    padding: 10px 20px;
    border: none;
    transition: 0.3s;
}

.stButton>button:hover {
    transform: scale(1.05);
    box-shadow: 0px 0px 15px rgba(255, 94, 98, 0.6);
}

</style>
""", unsafe_allow_html=True)

# ---------------- PAGE 1 ----------------
if st.session_state.page == "input":

    st.markdown('<div class="title">🧪 Smart Water Jug Solver</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">AI Driven Water Jug Solution</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="box">
    Intelligently compute the optimal steps to achieve your target volume using smart jug operations.
    </div>
    """, unsafe_allow_html=True)
    st.write("")

    col1, col2 = st.columns(2)

    with col1:
        cap1 = st.number_input("💧 Jug A Capacity(litre)",min_value=1,step=1)

    with col2:
        cap2 = st.number_input("💧 Jug B Capacity(litre)",min_value=1,step=1)


    target = st.number_input("🎯 Target Volume",min_value=1,step=1)

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("🚀 Solve Problem"):

        if target > max(cap1, cap2) or target % math.gcd(cap1, cap2) != 0:
            st.error("❌ Target cannot be achieved with given capacities")
        else:
            st.session_state.cap1 = cap1
            st.session_state.cap2 = cap2
            st.session_state.target = target
            st.session_state.page = "solution"
            st.rerun()

# ---------------- PAGE 2 ----------------
elif st.session_state.page == "solution":

    st.markdown('<div class="title">🧪 Solution Visualization</div>', unsafe_allow_html=True)

    cap1 = st.session_state.cap1
    cap2 = st.session_state.cap2
    target = st.session_state.target

    st.write(f"**Jug A Capacity:** {cap1}")
    st.write(f"**Jug B Capacity:** {cap2}")
    st.write(f"**Target Volume:** {target}")

    # LOGIC
    def water_jug(cap1, cap2, target):
        x, y = 0, 0
        steps = []

        while True:
            steps.append((x, y))

            if x == target or y == target:
                break

            if y == 0:
                y = cap2
            elif x == cap1:
                x = 0
            else:
                pour = min(y, cap1 - x)
                x += pour
                y -= pour

        return steps

    # DRAW JUG
    def draw_jug(value, capacity):
        height = int((value / capacity) * 100)

        return f"""
        <div style="width:90px;height:170px;border:3px solid white;
                    position:relative;background:#111;border-radius:12px;overflow:hidden;">
            <div style="position:absolute;bottom:0;width:100%;
                        height:{height}%;
                        background:linear-gradient(to top,#00c6ff,#0072ff);
                        transition:height 0.8s;"></div>
        </div>
        <p style="text-align:center;color:white;font-weight:bold;">{value}</p>
        """

    steps = water_jug(cap1, cap2, target)

    st.success("✅ Solution Found!")

    jug_area = st.empty()
    steps_container = st.container()

    jug1_vals, jug2_vals = [], []

    for i, (x, y) in enumerate(steps):

        jug_area.markdown(f"""
        <div style="display:flex;justify-content:center;gap:60px;">
            {draw_jug(x, cap1)}
            {draw_jug(y, cap2)}
        </div>
        """, unsafe_allow_html=True)

        steps_container.write(f"Step {i+1} → ({x}, {y})")

        jug1_vals.append(x)
        jug2_vals.append(y)

        time.sleep(1)

    st.subheader("📊 Progress Graph")
    st.bar_chart({
        "Jug A": jug1_vals,
        "Jug B": jug2_vals
    })

    if st.button("⬅️ Back"):
        st.session_state.page = "input"
        st.rerun()
