"""Pandas Panic — companion script.

The same five cleaning steps from the browser game, as real pandas code.
Run it with:  python clean_data.py
(Requires pandas:  pip install pandas)
"""

import pandas as pd


def messy_frame() -> pd.DataFrame:
    """The deliberately dirty dataset used in the game."""
    return pd.DataFrame(
        {
            "name": ["  Ada  ", "Bola", "Bola", "Chidi", "Dara"],
            "city": ["LAGOS", "abuja", "abuja", "Kano", "lagos"],
            "age": [29, 34, 34, None, 41],
            "score": ["85", "92", "92", "78", "88"],  # numbers stored as text
        }
    )


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Apply the five fixes, then validate the result."""
    df = df.drop_duplicates()                                # duplicate rows
    df["age"] = df["age"].fillna(df["age"].median())         # missing values
    df["name"] = df["name"].str.strip()                      # stray spaces
    df["city"] = df["city"].str.title()                      # capitalisation
    df["score"] = pd.to_numeric(df["score"])                 # text -> numbers

    # Validate: nothing dirty should survive.
    assert not df.duplicated().any(), "duplicates remain"
    assert df["age"].notna().all(), "missing ages remain"
    assert (df["name"] == df["name"].str.strip()).all(), "untrimmed names remain"
    assert pd.api.types.is_numeric_dtype(df["score"]), "score is not numeric"
    return df.reset_index(drop=True)


if __name__ == "__main__":
    print("Before:\n", messy_frame(), "\n")
    print("After:\n", clean(messy_frame()))
