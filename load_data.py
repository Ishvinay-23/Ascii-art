import pandas as pd

REQUIRED_COLUMNS = ["Student_ID", "Teaching", "Content", "Interaction", "Overall"]

def load_and_validate_csv(file_obj):
    """
    Reads the uploaded CSV file and validates required columns.
    Returns (DataFrame, error_message).
    """

    try:
        df = pd.read_csv(file_obj)
    except Exception as e:
        return None, f"Error reading CSV file: {e}"

    # Check required columns
    for col in REQUIRED_COLUMNS:
        if col not in df.columns:
            return None, f"Missing required column: {col}"

    rating_cols = ["Teaching", "Content", "Interaction", "Overall"]

    # Convert ratings to numeric
    df[rating_cols] = df[rating_cols].apply(pd.to_numeric, errors="coerce")

    # Remove rows with missing or invalid values
    df = df.dropna(subset=rating_cols)

    # Check rating range
    for col in rating_cols:
        if not df[col].between(1, 5).all():
            return None, f"Values in column '{col}' must be between 1 and 5."

    # Convert to integer
    df[rating_cols] = df[rating_cols].astype(int)

    return df, ""
