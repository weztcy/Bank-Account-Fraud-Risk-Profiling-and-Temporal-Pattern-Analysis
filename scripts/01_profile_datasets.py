import json
from pathlib import Path
import numpy as np
import pandas as pd

DATASET_DIR = Path("dataset")
OUT_JSON = Path("scripts/profiling_summary.json")


def profile_all_variants() -> dict:
    summary = {"variants": {}, "base_detail": {}}
    csv_files = [
        "Base.csv",
        "Variant I.csv",
        "Variant II.csv",
        "Variant III.csv",
        "Variant IV.csv",
        "Variant V.csv",
    ]
    for fname in csv_files:
        fpath = DATASET_DIR / fname
        df = pd.read_csv(fpath)
        fraud_count = int(df["fraud_bool"].sum())
        total_rows = int(len(df))
        months = sorted(df["month"].unique().tolist())
        dups = int(df.duplicated().sum())
        nulls = int(df.isna().sum().sum())
        summary["variants"][fname] = {
            "rows": total_rows,
            "columns": int(df.shape[1]),
            "column_names": df.columns.tolist(),
            "fraud_count": fraud_count,
            "fraud_rate_pct": round(fraud_count / total_rows * 100, 4),
            "months": months,
            "duplicate_rows": dups,
            "total_nulls": nulls,
            "monthly_fraud": (
                df.groupby("month")["fraud_bool"]
                .agg(applications="count", frauds="sum")
                .assign(fraud_rate_pct=lambda x: (x["frauds"] / x["applications"] * 100).round(4))
                .reset_index()
                .to_dict(orient="records")
            ),
        }
        if fname == "Base.csv":
            summary["base_detail"] = profile_base_detail(df)
        del df
    return summary


def profile_base_detail(df: pd.DataFrame) -> dict:
    detail = {
        "dtypes": {col: str(dtype) for col, dtype in df.dtypes.items()},
        "numeric_stats": {},
        "categorical_stats": {},
        "sentinel_and_validity": {},
        "outliers_iqr": {},
    }

    cat_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()
    num_cols = [c for c in df.columns if c not in cat_cols]

    for col in num_cols:
        s = df[col]
        q1 = float(s.quantile(0.25))
        q3 = float(s.quantile(0.75))
        iqr = q3 - q1
        lower_fence = q1 - 1.5 * iqr
        upper_fence = q3 + 1.5 * iqr
        outlier_cnt = int(((s < lower_fence) | (s > upper_fence)).sum()) if iqr > 0 else 0
        neg_cnt = int((s < 0).sum())
        eq_neg1_cnt = int((s == -1).sum())
        detail["numeric_stats"][col] = {
            "non_null": int(s.notna().sum()),
            "nulls": int(s.isna().sum()),
            "nunique": int(s.nunique()),
            "min": round(float(s.min()), 6),
            "p01": round(float(s.quantile(0.01)), 6),
            "q25": round(q1, 6),
            "median": round(float(s.median()), 6),
            "mean": round(float(s.mean()), 6),
            "std": round(float(s.std()), 6),
            "q75": round(q3, 6),
            "p99": round(float(s.quantile(0.99)), 6),
            "max": round(float(s.max()), 6),
            "neg_count": neg_cnt,
            "neg_pct": round(neg_cnt / len(s) * 100, 4),
            "eq_neg1_count": eq_neg1_cnt,
            "eq_neg1_pct": round(eq_neg1_cnt / len(s) * 100, 4),
        }
        detail["outliers_iqr"][col] = {
            "iqr": round(iqr, 6),
            "lower_fence": round(lower_fence, 6),
            "upper_fence": round(upper_fence, 6),
            "outlier_count": outlier_cnt,
            "outlier_pct": round(outlier_cnt / len(s) * 100, 4),
        }

    for col in cat_cols:
        s = df[col]
        vc = s.value_counts(dropna=False)
        fraud_by_cat = (
            df.groupby(col)["fraud_bool"]
            .agg(applications="count", frauds="sum")
            .assign(fraud_rate_pct=lambda x: (x["frauds"] / x["applications"] * 100).round(4))
            .reset_index()
            .sort_values("applications", ascending=False)
            .to_dict(orient="records")
        )
        detail["categorical_stats"][col] = {
            "nunique": int(s.nunique()),
            "nulls": int(s.isna().sum()),
            "top_values": {str(k): int(v) for k, v in vc.items()},
            "fraud_breakdown": fraud_by_cat,
        }

    # Explicit domain/sentinel checks
    sentinel_checks = {
        "prev_address_months_count_eq_neg1": int((df["prev_address_months_count"] == -1).sum()),
        "current_address_months_count_eq_neg1": int((df["current_address_months_count"] == -1).sum()),
        "bank_months_count_eq_neg1": int((df["bank_months_count"] == -1).sum()),
        "intended_balcon_amount_lt_0": int((df["intended_balcon_amount"] < 0).sum()),
        "session_length_in_minutes_lt_0": int((df["session_length_in_minutes"] < 0).sum()),
        "device_distinct_emails_8w_eq_neg1": int((df["device_distinct_emails_8w"] == -1).sum()),
        "velocity_6h_lt_0": int((df["velocity_6h"] < 0).sum()),
        "credit_risk_score_lt_0": int((df["credit_risk_score"] < 0).sum()),
        "days_since_request_lt_0": int((df["days_since_request"] < 0).sum()),
        "customer_age_values": sorted(df["customer_age"].unique().tolist()),
        "income_values": sorted([round(float(x), 2) for x in df["income"].unique()]),
        "proposed_credit_limit_values": sorted([float(x) for x in df["proposed_credit_limit"].unique()]),
        "device_fraud_count_values": sorted(df["device_fraud_count"].unique().tolist()),
    }
    detail["sentinel_and_validity"] = sentinel_checks
    return detail


if __name__ == "__main__":
    result = profile_all_variants()
    OUT_JSON.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(f"Profiling completed. Saved to {OUT_JSON}")
    for fname, v in result["variants"].items():
        print(
            f"{fname}: {v['rows']:,} rows, {v['columns']} cols, "
            f"frauds={v['fraud_count']:,} ({v['fraud_rate_pct']}%), "
            f"months={v['months']}, dups={v['duplicate_rows']}, nulls={v['total_nulls']}"
        )
