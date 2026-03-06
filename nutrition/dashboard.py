import streamlit as st

def show_diagnostic_report(food, df):
    """Visualizes nutritional metrics and body-part mapping."""
    st.title(f"📊 Diagnostic Dashboard: {food}")
    
    # Fetching row from Module 1's data
    res = df[df["FoodName"].str.contains(food, case=False)].iloc[0]
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Energy", f"{res['Calories']} kcal")
    col2.metric("Target Organ", res['TargetBodyPart'])
    col3.metric("Category", res['Category'])
    
    st.success(f"**Health Benefit:** {res['Benefits']}")
    st.info(f"**Traditional Value:** {res['TraditionalValue']}")