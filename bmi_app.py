import streamlit as st

# --- PAGE CONFIG ---
st.set_page_config(page_title="BMI Calculator by Fandi", page_icon="⚖️", layout="centered")

# --- CUSTOM STYLING ---
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stButton>button {
        width: 100%;
        border-radius: 20px;
        height: 3em;
        background-color: #4CAF50;
        color: white;
        font-weight: bold;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0px 4px 6px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_globals=True)

# --- HEADER ---
st.title("⚖️ BMI Calculator by Fandi")
st.markdown("---")

# --- INPUT SECTION ---
with st.container():
    st.subheader("👤 Personal Details")
    name = st.text_input("What is your name?", placeholder="e.g. John Doe")
    
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        weight_kg = st.number_input("Weight (kg)", min_value=1.0, max_value=300.0, value=70.0, step=0.1)
    with col2:
        feet = st.number_input("Height (ft)", min_value=1, max_value=8, value=5)
    with col3:
        inches = st.number_input("Height (in)", min_value=0, max_value=11, value=7)

# --- CALCULATION ---
total_inches = (feet * 12) + inches
height_m = total_inches * 0.0254
bmi = weight_kg / (height_m ** 2)

st.markdown("###") # Adds some vertical space

if st.button("Generate Health Report"):
    st.balloons() # Visual celebration
    
    # Results Display
    st.markdown(f"## Hello, {name}!")
    
    # Metric cards for a "Dashboard" look
    m1, m2 = st.columns(2)
    m1.metric("Your BMI", f"{round(bmi, 1)}")
    
    # Classification Logic
    if bmi < 18.5:
        category = "Underweight"
        color = "warning"
        m2.metric("Status", "Underweight", delta="- Low", delta_color="inverse")
    elif 18.5 <= bmi <= 24.9:
        category = "Normal Weight"
        color = "success"
        m2.metric("Status", "Healthy", delta="Optimal")
    elif 25 <= bmi <= 29.9:
        category = "Overweight"
        color = "info"
        m2.metric("Status", "Overweight", delta="+ High", delta_color="normal")
    else:
        category = "Obese"
        color = "error"
        m2.metric("Status", "Obese", delta="++ Very High", delta_color="normal")

    # Final Advice Box
    if category == "Normal Weight":
        st.success(f"Great job, {name}! You are within the healthy range. Keep up the active lifestyle!")
    else:
        st.info(f"Analysis: You are categorized as **{category}**. Consider consulting a health professional for personalized advice.")

# --- FOOTER ---
st.markdown("---")
st.caption("Developed with ❤️ by Fandi | Stay Healthy!")
