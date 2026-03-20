import streamlit as st
import math
import time

st.set_page_config(page_title="Smart Mixing Lab", layout="centered")

st.title("🧪 Smart Mixing Lab")

# INPUTS
cap1 = st.number_input("Jug1 Capacity", min_value=1, step=1)
cap2 = st.number_input("Jug2 Capacity", min_value=1, step=1)
target = st.number_input("Target", min_value=1, step=1)

# LOGIC
def water_jug(cap1, cap2, target):
    x = 0
    y = 0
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
    <div style="width:80px;height:150px;border:3px solid black;
                position:relative;background:white;border-radius:10px;overflow:hidden;">
        <div style="position:absolute;bottom:0;width:100%;
                    height:{height}%;
                    background:linear-gradient(to top,#0040ff,#1c9eff,#6fe7ff);
                    transition:height 0.8s;"></div>
    </div>
    <p style="text-align:center;">{value}</p>
    """


# BUTTON
if st.button("Calculate"):

    if target > max(cap1, cap2) or target % math.gcd(cap1, cap2) != 0:
        st.error("❌ Target cannot be achieved")

    else:
        steps = water_jug(cap1, cap2, target)

        st.success("✅ Solution Found")

        jug_area = st.empty()
        steps_container = st.container()   # ✅ FIX HERE

        jug1_vals = []
        jug2_vals = []

        # LOOP
        for i, (x, y) in enumerate(steps):

            # JUG ANIMATION
            jug_area.markdown(f"""
            <div style="display:flex;justify-content:center;gap:40px;">
                {draw_jug(x, cap1)}
                {draw_jug(y, cap2)}
            </div>
            """, unsafe_allow_html=True)

            # ✅ ADD STEP (NOT REPLACE)
            steps_container.write(f"Step {i+1} → ({x}, {y})")

            jug1_vals.append(x)
            jug2_vals.append(y)

            time.sleep(1)

        # GRAPH
        st.subheader("📊 Graph")
        st.bar_chart({
            "Jug1": jug1_vals,
            "Jug2": jug2_vals
        })