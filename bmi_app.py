import streamlit as st

# --- PAGE CONFIG ---
st.set_page_config(page_title="BMI Calculator by Fandi", page_icon="⚖️", layout="centered")

# --- DYNAMIC THEMING ---
# Using Neon Teal (#00f2ea) - looks amazing on both black and white!
st.markdown("""
    <style>
    /* Button Styling */
    .stButton>button {
        width: 100%;
        border-radius: 12px;
        height: 3.5em;
        background: linear-gradient(45deg, #00c6ff, #0072ff);
        color: white !important;
        font-weight: bold;
        border: none;
        transition: 0.3s;
        font-size: 20px;
    }
    .stButton>button:hover {
        transform: scale(1.02);
        box-shadow: 0px 5px 15px rgba(0, 198, 255, 0.4);
    }
    
    /* Input Box focus color */
    input {
        border-color: #00c6ff !important;
    }

    /* Modern Card Look */
    div[data-testid="stMetric"] {
        background: rgba(128, 128, 128, 0.1);
        border: 1px solid rgba(128, 128, 128, 0.2);
        padding: 20px;
        border-radius: 15px;
        backdrop-filter: blur(5px);
    }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER ---
st.title("⚖️ BMI Calculator by Fandi")
st.write("Professional Health Monitoring Tool")
st.markdown("---")

# --- INPUT SECTION ---
with st.container():
    name = st.text_input("👤 Enter your name", placeholder="e.g. Fandi")
    
    col_w, col_h1, col_h2 = st.columns(3)
    
    with col_w:
        weight_kg = st.number_input("Weight (kg)", min_value=1.0, value=70.0)
    with col_h1:
        feet = st.number_input("Height (ft)", min_value=1, max_value=8, value=5)
    with col_h2:
        inches = st.number_input("Height (in)", min_value=0, max_value=11, value=7)

st.markdown("###")

# --- CALCULATION ---
if st.button("Analyze My Health"):
    if name:
        total_inches = (feet * 12) + inches
        height_m = total_inches * 0.0254
        bmi = weight_kg / (height_m ** 2)
        
        st.balloons()
        st.subheader(f"📊 Health Report for {name}")
        
        # Display Metrics
        m1, m2 = st.columns(2)
        m1.metric("Body Mass Index", f"{round(bmi, 2)}")
        
        # Logic for category and dynamic color messages
        if bmi < 18.5:
            st.warning("⚠️ Category: **Underweight**")
            st.write("Consider a balanced diet with more calories.")
        elif 18.5 <= bmi <= 24.9:
            st.success("✅ Category: **Normal Weight**")
            st.write("Perfect! You are in the ideal range. Keep it up!")
        elif 25 <= bmi <= 29.9:
            st.info("⚠️ Category: **Overweight**")
            st.write("A bit over the ideal range. Try to incorporate more movement into your day.")
        else:
            st.error("🚨 Category: **Obese**")
            st.write("It is recommended to consult with a healthcare provider for a fitness plan.")
            
    else:
        st.error("Please enter your name first!")

# --- FOOTER ---
st.markdown("---")
st.caption("🚀 Developed by **Fandi** | Optimized for Light & Dark Mode")
