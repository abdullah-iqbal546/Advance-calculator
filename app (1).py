import streamlit as st
import numpy as np

st.set_page_config(page_title="Student Calculator", page_icon="📐", layout="centered")

st.title("📐 Student-Friendly Calculator")
st.write("A simple calculator with **Basic, Scientific, and Engineering modes**.")

# Sidebar Menu
mode = st.sidebar.radio("🔎 Choose Mode:", ["🧮 Basic", "📊 Scientific", "⚡ Engineering"])

# ---------------- BASIC CALCULATOR ----------------
if mode == "🧮 Basic":
    st.header("🧮 Basic Calculator")

    num1 = st.number_input("Enter first number", value=0.0)
    num2 = st.number_input("Enter second number", value=0.0)

    operation = st.selectbox("Select operation", ["Addition", "Subtraction", "Multiplication", "Division"])

    if operation == "Addition":
        st.success(f"✅ Result = {num1 + num2}")
    elif operation == "Subtraction":
        st.success(f"✅ Result = {num1 - num2}")
    elif operation == "Multiplication":
        st.success(f"✅ Result = {num1 * num2}")
    elif operation == "Division":
        if num2 != 0:
            st.success(f"✅ Result = {num1 / num2}")
        else:
            st.error("❌ Division by zero is not allowed")

# ---------------- SCIENTIFIC CALCULATOR ----------------
elif mode == "📊 Scientific":
    st.header("📊 Scientific Calculator")

    num = st.number_input("Enter a number", value=0.0)
    sci_op = st.selectbox("Select function", 
                          ["Sine", "Cosine", "Tangent", "Square Root", "Logarithm (ln)", "Exponential (e^x)"])

    if sci_op == "Sine":
        st.success(f"✅ sin({num}) = {np.sin(np.radians(num)):.4f}")
    elif sci_op == "Cosine":
        st.success(f"✅ cos({num}) = {np.cos(np.radians(num)):.4f}")
    elif sci_op == "Tangent":
        st.success(f"✅ tan({num}) = {np.tan(np.radians(num)):.4f}")
    elif sci_op == "Square Root":
        if num >= 0:
            st.success(f"✅ √{num} = {np.sqrt(num):.4f}")
        else:
            st.error("❌ Square root of negative number is not defined")
    elif sci_op == "Logarithm (ln)":
        if num > 0:
            st.success(f"✅ ln({num}) = {np.log(num):.4f}")
        else:
            st.error("❌ Logarithm only defined for positive numbers")
    elif sci_op == "Exponential (e^x)":
        st.success(f"✅ e^{num} = {np.exp(num):.4f}")

# ---------------- ENGINEERING CALCULATOR ----------------
elif mode == "⚡ Engineering":
    st.header("⚡ Engineering Calculator")

    eng_op = st.selectbox("Choose formula", 
                          ["Ohm's Law (V = I × R)", "Stress (σ = F / A)", 
                           "Kinetic Energy (KE = 1/2 m v²)", "Projectile Range"])

    if eng_op == "Ohm's Law (V = I × R)":
        I = st.number_input("Current (A)", value=1.0)
        R = st.number_input("Resistance (Ω)", value=1.0)
        st.success(f"✅ Voltage = {I*R:.2f} V")

    elif eng_op == "Stress (σ = F / A)":
        F = st.number_input("Force (N)", value=100.0)
        A = st.number_input("Area (m²)", value=0.01)
        if A > 0:
            st.success(f"✅ Stress = {F/A:.2f} Pa")
        else:
            st.error("❌ Area must be greater than zero")

    elif eng_op == "Kinetic Energy (KE = 1/2 m v²)":
        m = st.number_input("Mass (kg)", value=1.0)
        v = st.number_input("Velocity (m/s)", value=10.0)
        st.success(f"✅ Kinetic Energy = {0.5*m*v**2:.2f} J")

    elif eng_op == "Projectile Range":
        v0 = st.number_input("Initial Velocity (m/s)", value=20.0)
        angle = st.slider("Launch Angle (°)", 0, 90, 45)
        g = 9.81
        theta = np.radians(angle)
        range_ = (v0**2 * np.sin(2*theta)) / g
        st.success(f"✅ Range = {range_:.2f} m")
