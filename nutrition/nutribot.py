import streamlit as st

def run_ai_consultant(df):
    """Localized chatbot for nutritional queries."""
    st.subheader("💬 NutriBot Intelligence")
    query = st.text_input("Ask: 'What is good for Heart?' or search specific fruits.")
    
    if query:
        q = query.lower()
        # Logic to scan the global repository
        match_part = df[df["TargetBodyPart"].str.contains(q, case=False)]
        
        if not match_part.empty:
            foods = ", ".join(match_part["FoodName"].tolist())
            st.write(f"For **{q}** health, I recommend: {foods}")
        else:
            st.write("Processing... Try searching for 'Eyes' or 'Skin'.")