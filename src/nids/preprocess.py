"""Load and preprocess the NSL-KDD dataset."""

import pandas as pd
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from .columns import COLUMN_NAMES, CATEGORICAL_COLUMNS, ATTACK_CATEGORY


def load_raw(path):
    """Read a raw NSL-KDD file (KDDTrain+.txt / KDDTest+.txt) into a DataFrame."""
    df = pd.read_csv(path, names=COLUMN_NAMES)
    df = df.drop(columns=["difficulty"])  # not a real feature
    return df


def make_labels(df, mode="binary"):
    """Return (features_df, label_series).

    mode='binary'  -> normal(0) vs attack(1)
    mode='category'-> normal / dos / probe / r2l / u2r
    """
    category = df["label"].map(ATTACK_CATEGORY)
    if category.isna().any():
        unknown = df.loc[category.isna(), "label"].unique()
        raise ValueError(f"Unmapped attack labels found: {unknown}")

    if mode == "binary":
        y = (category != "normal").astype(int)
    elif mode == "category":
        y = category
    else:
        raise ValueError("mode must be 'binary' or 'category'")

    X = df.drop(columns=["label"])
    return X, y


def build_preprocessor(numeric_columns):
    """Build a ColumnTransformer: scale numerics, one-hot the categoricals.

    ---------------------------------------------------------------
    TODO (this is YOURS to own — it's the interesting engineering):
    Right now every numeric column is scaled and every categorical is
    one-hot encoded. But NSL-KDD has quirks worth handling:
      - `num_outbound_cmds` is always 0 -> drop it (zero variance).
      - `src_bytes` / `dst_bytes` are heavily right-skewed -> try a
        log1p transform and compare model performance.
      - `service` has ~70 categories -> one-hot explodes dimensionality;
        try frequency encoding or grouping rare services as "other".
    Pick at least one, implement it, and note the accuracy delta in the
    README. THIS is what makes the project yours in a portfolio review.
    ---------------------------------------------------------------
    """
    return ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), numeric_columns),
            ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_COLUMNS),
        ]
    )
