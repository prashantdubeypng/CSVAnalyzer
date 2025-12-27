import pandas as pd
from pipeline.loaddata import LoadData


def clean_data(data_path, primary_key):
    loader = LoadData(data_path)
    df = loader.savedata()

    if not isinstance(df, pd.DataFrame):
        raise ValueError("Loaded data is not a DataFrame")

    key_fields = [primary_key] if isinstance(primary_key, str) else list(primary_key)
    for key in key_fields:
        if key not in df.columns:
            raise ValueError(f"Primary key '{key}' not in the dataset")

    missing_before = df.isna().sum().to_dict()
    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            median_value = df[col].median()
            df[col] = df[col].fillna(median_value)
        else:
            df[col] = df[col].fillna("NA")

    report = {"missing_values_before": missing_before}

    duplicate_rows = df[df.duplicated(subset=key_fields, keep=False)]
    duplicate_count = len(duplicate_rows)
    df = df.drop_duplicates(subset=key_fields, keep="first")
    report["duplicate_rows_detected"] = duplicate_count

    invalid_numeric = {}
    for col in df.select_dtypes(include="number").columns:
        invalid_count = (df[col] < 0).sum()
        if invalid_count > 0:
            invalid_numeric[col] = invalid_count
            df.loc[df[col] < 0, col] = 0

    report["invalid_numeric_values"] = invalid_numeric
    report["rows_after_cleaning"] = len(df)
    report["columns"] = list(df.columns)

    return df, report


