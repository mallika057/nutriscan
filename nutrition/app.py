import streamlit as st
import data_engine as m1
import vision_port as m2
import dashboard as m3
import nutribot as m4

# ORCHESTRATION LOGIC
st.set_page_config(page_title="NutriScan AI", layout="wide")

if 'step' not in st.session_state: st.session_state.step = 1
df = m1.load_repository() # Accessing Module 1

# STEP 1: WELCOME
if st.session_state.step == 1:
    st.title("🛡️ NutriScan: Functional Health Intelligence")
    st.write("Advanced Anatomical Mapping System.")
    if st.button("Initialize System ➡️"):
        st.session_state.step = 2
        st.rerun()

# STEP 2: VISION PORT
elif st.session_state.step == 2:
    img = st.camera_input("Scanner Port Active")
    if img:
        with st.spinner("Analyzing Vision Data..."):
            detected = m2.analyze_capture(img) # Accessing Module 2
            st.session_state.food = detected
            st.success(f"Detected: {detected}")
            if st.button("Generate Dashboard ✨"):
                st.session_state.step = 3
                st.rerun()

# STEP 3: DASHBOARD & CHAT
elif st.session_state.step == 3:
    m3.show_diagnostic_report(st.session_state.food, df) # Accessing Module 3
    st.markdown("---")
    m4.run_ai_consultant(df) # Accessing Module 4
    
    if st.button("🔄 Restart New Session"):
        st.session_state.step = 1
        st.rerun()