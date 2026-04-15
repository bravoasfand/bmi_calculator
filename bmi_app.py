import streamlit as st

# Set page title
st.set_page_config(page_title="My BMI Calculator")

# App Header
st.title("⚖️ BMI Health Calculator")
st.write("Enter your details below to see your BMI result.")

# User Inputs
name = st.text_input("Enter your name:")

# Create columns for height
col1, col2 = st.columns(2)
with col1:
    feet = st.number_input("Height (Feet)", min_value=1, max_value=8, value=5)
with col2:
    inches = st.number_input("Height (Inches)", min_value=0, max_value=11, value=7)

weight_kg = st.number_input("Weight (in kg)", min_value=1.0, value=70.0)

# Calculate button
if st.button("Calculate BMI"):
    # 1. Logic for conversion
    total_inches = (feet * 12) + inches
    height_m = total_inches * 0.0254
    
    # 2. Calculate BMI
    bmi = weight_kg / (height_m ** 2)
    
    # 3. Output results
    st.divider()
    st.subheader(f"Results for {name}")
    st.write(f"Your BMI is: **{round(bmi, 2)}**")
    
    if bmi < 18.5:
        st.warning("Classification: Underweight")
    elif 18.5 <= bmi <= 24.9:
        st.success("Classification: Normal weight")
    elif 25 <= bmi <= 29.9:
        st.info("Classification: Overweight")
    else:
        st.error("Classification: Obese")
