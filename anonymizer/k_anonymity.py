import pandas as pd

def apply_k_anonymity(df, quasi_identifiers, k=2):
    """
    Applies k-anonymity on dataset

    Parameters:
    df : pandas DataFrame
    quasi_identifiers : list of columns
    k : anonymity value

    Returns:
    k-anonymous DataFrame
    """

    # Count records in each equivalence class
    group_counts = (
        df.groupby(quasi_identifiers)
        .size()
        .reset_index(name="count")
    )

    # Merge counts back to dataset
    df = df.merge(group_counts, on=quasi_identifiers)

    # Keep only rows where count >= k
    df_k = df[df["count"] >= k]

    # Remove helper column
    df_k = df_k.drop(columns=["count"])

    return df_k
