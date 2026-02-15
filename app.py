import streamlit as st
import numpy as np

st.set_page_config(page_title="Wireless Fading Channel Calculator", layout="centered")

st.title("CAPSTONE PROJECT 7")
st.subheader("Wireless Fading Channel Modeling Calculator")

st.write("""
This tool supports:
- Conditional Probability
- Joint & Marginal Probability
- Autocorrelation (Stationary Process)
- Linear System Output (Random Input)
""")

# --------------------------
st.header("1) Conditional Probability")
joint = st.number_input("Enter P(A ∩ B)", min_value=0.0, max_value=1.0, value=0.2, step=0.01)
pb = st.number_input("Enter P(B)", min_value=0.0, max_value=1.0, value=0.5, step=0.01)

if st.button("Calculate P(A|B)"):
    if pb == 0:
        st.error("P(B) cannot be 0")
    else:
        st.success(f"P(A|B) = {joint/pb:.4f}")

# --------------------------
st.header("2) Joint and Marginal Probability (2x2)")
st.write("Enter Joint Probability Table values (must sum to 1)")

p11 = st.number_input("P(X=0, Y=0)", value=0.1, step=0.01)
p12 = st.number_input("P(X=0, Y=1)", value=0.2, step=0.01)
p21 = st.number_input("P(X=1, Y=0)", value=0.3, step=0.01)
p22 = st.number_input("P(X=1, Y=1)", value=0.4, step=0.01)

joint_matrix = np.array([[p11, p12],
                         [p21, p22]])

if st.button("Calculate Marginals"):
    total = joint_matrix.sum()
    if abs(total - 1.0) > 0.01:
        st.warning(f"Total = {total:.3f}. Ideally it should be 1.")
    px = joint_matrix.sum(axis=1)  # P(X)
    py = joint_matrix.sum(axis=0)  # P(Y)

    st.write("Joint Matrix:")
    st.table(joint_matrix)

    st.write("Marginal P(X):")
    st.write(f"P(X=0) = {px[0]:.4f},  P(X=1) = {px[1]:.4f}")

    st.write("Marginal P(Y):")
    st.write(f"P(Y=0) = {py[0]:.4f},  P(Y=1) = {py[1]:.4f}")

# --------------------------
st.header("3) Autocorrelation (Stationary Check)")
signal_str = st.text_input("Enter signal values (comma separated)", "2, 3, 5, 4, 3, 2")

if st.button("Compute Autocorrelation"):
    try:
        x = np.array([float(i.strip()) for i in signal_str.split(",")])
        mean = np.mean(x)
        var = np.var(x)
        st.write(f"Mean = {mean:.4f}")
        st.write(f"Variance (Rxx(0)) = {var:.4f}")
        st.success("Stationary assumption can be checked using constant mean/variance.")
    except:
        st.error("Please enter valid numbers separated by commas.")

# --------------------------
st.header("4) Linear System with Random Input")
x = st.number_input("Input value x(t)", value=5.0, step=1.0)
h = st.number_input("System gain h", value=2.0, step=0.5)

if st.button("Compute Output"):
    y = x * h
    st.success(f"Output y(t) = h * x(t) = {y:.4f}")
