import pandas as pd

def load_repository():
    """Load localized nutritional data from CSV."""
    try:
        # Categorized by Fruits, Veggies, Millets, etc.
        return pd.read_csv("nutrition_data.csv")
    except:
        # Fallback if file is missing
        return pd.DataFrame()

def filter_by_body_part(df, part):
    """Filter records based on target anatomical organs."""
    return df[df["TargetBodyPart"].str.contains(part, case=False)]