def compute_stats(df, col):
    data = df[col].dropna()

    q1 = data.quantile(0.25)
    q3 = data.quantile(0.75)
    iqr = q3 - q1

    outliers = data[(data < q1 - 1.5 * iqr) | (data > q3 + 1.5 * iqr)]

    mode_series = data.mode()
    mode_value = mode_series.iloc[0] if not mode_series.empty else None

    return {
        "mean": float(data.mean()),
        "median": float(data.median()),
        "mode": float(mode_value) if mode_value is not None else None,
        "std": float(data.std()),
        "min": float(data.min()),
        "max": float(data.max()),
        "q1": float(q1),
        "q3": float(q3),
        "iqr": float(iqr),
        "p05": float(data.quantile(0.05)),
        "p95": float(data.quantile(0.95)),
        "outlier_count": int(len(outliers)),
    }


def compute_type_stats(df, type_col="Type"):
    type_stats = {}

    if type_col not in df.columns:
        return type_stats

    numeric_cols = df.select_dtypes(include="number").columns

    grouped = df.groupby(type_col)

    for group_name, group_df in grouped:
        group_summary = {}

        for col in numeric_cols:
            data = group_df[col].dropna()
            if data.empty:
                continue

            group_summary[col] = {
                "mean": float(data.mean()),
                "median": float(data.median()),
                "min": float(data.min()),
                "max": float(data.max()),
                "std": float(data.std())
            }

        type_stats[str(group_name)] = group_summary

    return type_stats
