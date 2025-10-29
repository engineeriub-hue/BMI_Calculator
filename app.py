import streamlit as st

st.set_page_config(page_title="💪 BMI Calculator", page_icon="⚖️")

st.title("💪 Body Mass Index (BMI) Calculator")

st.write("Calculate your BMI and check your health category instantly!")

st.divider()

# --- Input fields ---
weight = st.number_input("Enter your weight (in kilograms):", min_value=0.0, step=0.1)
height = st.number_input("Enter your height (in meters):", min_value=0.0, step=0.01)

if st.button("Calculate BMI"):
    if height > 0:
        bmi = weight / (height ** 2)
        st.success(f"Your BMI is **{bmi:.2f}**")

        # Determine category
        if bmi < 18.5:
            st.info("🟦 You are **Underweight**.")
        elif 18.5 <= bmi < 24.9:
            st.success("🟩 You are in the **Normal weight** range.")
        elif 25 <= bmi < 29.9:
            st.warning("🟨 You are **Overweight**.")
        else:
            st.error("🟥 You are in the **Obese** range.")
    else:
        st.error("Please enter a valid height greater than 0.")

st.divider()
st.caption("Made with ❤️ using Streamlit on Hugging Face Spaces")
