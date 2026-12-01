import json
from pathlib import Path
import numpy as np
import pandas as pd

DATASET_DIR = Path("dataset")
OUT_VALIDATION = Path("scripts/cleaning_transformation_validation.json")


def build_cleaned_and_transformed():
    raw_path = DATASET_DIR / "Base.csv"
    df_raw = pd.read_csv(raw_path)

    # ---- STAGE 4: DATA CLEANING ----
    df_clean = df_raw.copy()
    cleaning_log = {
        "raw_rows": int(len(df_raw)),
        "raw_cols": int(df_raw.shape[1]),
        "interventions": [],
    }

    # 1. Sentinel -1 -> NaN for duration/count fields, preserving companion flags
    sentinel_neg1_cols = [
        "prev_address_months_count",
        "current_address_months_count",
        "bank_months_count",
        "session_length_in_minutes",
        "device_distinct_emails_8w",
    ]
    for col in sentinel_neg1_cols:
        cnt = int((df_clean[col] == -1).sum())
        df_clean[f"{col}_is_missing_sentinel"] = (df_clean[col] == -1).astype("int8")
        df_clean[col] = df_clean[col].replace(-1, np.nan)
        cleaning_log["interventions"].append({
            "column": col,
            "issue": "Sentinel value -1 representing missing/not-applicable",
            "affected_rows": cnt,
            "affected_pct": round(cnt / len(df_clean) * 100, 4),
            "treatment": "Replaced -1 with NaN and added binary indicator column",
        })

    # 2. Negative velocity_6h (44 rows) -> clip to NaN/0 flag? Preserve raw, set clean velocity_6h_clean >= 0
    neg_vel_cnt = int((df_clean["velocity_6h"] < 0).sum())
    df_clean["velocity_6h_was_negative"] = (df_clean["velocity_6h"] < 0).astype("int8")
    df_clean.loc[df_clean["velocity_6h"] < 0, "velocity_6h"] = np.nan
    cleaning_log["interventions"].append({
        "column": "velocity_6h",
        "issue": "Negative application velocity (< 0) due to synthetic noise",
        "affected_rows": neg_vel_cnt,
        "affected_pct": round(neg_vel_cnt / len(df_clean) * 100, 4),
        "treatment": "Set negative values to NaN and recorded velocity_6h_was_negative flag",
    })

    # 3. intended_balcon_amount < 0 (742,523 rows) -> keep raw column + add positive-only clean column
    neg_bal_cnt = int((df_clean["intended_balcon_amount"] < 0).sum())
    df_clean["has_intended_balcon"] = (df_clean["intended_balcon_amount"] > 0).astype("int8")
    df_clean["intended_balcon_amount_clean"] = df_clean["intended_balcon_amount"].where(
        df_clean["intended_balcon_amount"] >= 0, np.nan
    )
    cleaning_log["interventions"].append({
        "column": "intended_balcon_amount",
        "issue": "Negative balance transfer amounts (< 0) indicating no balance transfer / noise",
        "affected_rows": neg_bal_cnt,
        "affected_pct": round(neg_bal_cnt / len(df_clean) * 100, 4),
        "treatment": "Preserved original values, added has_intended_balcon flag and intended_balcon_amount_clean (NaN when < 0)",
    })

    # 4. Standardize string columns (strip/uppercase consistency)
    for col in ["payment_type", "employment_status", "housing_status", "source", "device_os"]:
        df_clean[col] = df_clean[col].astype(str).str.strip()

    # 5. Flag zero-variance column device_fraud_count (retained in cleaned for traceability, excluded from transformed model)
    cleaning_log["interventions"].append({
        "column": "device_fraud_count",
        "issue": "Zero variance (all 1,000,000 rows equal 0)",
        "affected_rows": int(len(df_clean)),
        "affected_pct": 100.0,
        "treatment": "Retained in base_cleaned.csv for auditability; excluded from analytical fact table base_transformed.csv",
    })

    # Add deterministic application_id
    df_clean.insert(0, "application_id", np.arange(1, len(df_clean) + 1, dtype=np.int64))

    cleaned_path = DATASET_DIR / "base_cleaned.csv"
    df_clean.to_csv(cleaned_path, index=False)

    # ---- STAGE 5: DATA TRANSFORMATION ----
    df_trans = df_clean.drop(columns=["device_fraud_count"]).copy()

    # Categorical / label enrichments for Power BI readability (Bahasa Indonesia + standard technical terms)
    df_trans["fraud_status"] = np.where(df_trans["fraud_bool"] == 1, "Fraud", "Non-Fraud")
    df_trans["month_label"] = "Bulan " + df_trans["month"].astype(str)
    df_trans["month_period"] = np.where(df_trans["month"] <= 3, "Periode Awal (M0-M3)", "Periode Akhir (M4-M7)")

    # Income tier (income is 0.1..0.9 decile)
    df_trans["income_tier"] = pd.cut(
        df_trans["income"],
        bins=[0.0, 0.3, 0.6, 1.0],
        labels=["Rendah (0.1-0.3)", "Menengah (0.4-0.6)", "Tinggi (0.7-0.9)"],
        include_lowest=True,
    ).astype(str)

    # Age group (customer_age is decade 10..90)
    df_trans["age_group"] = pd.cut(
        df_trans["customer_age"],
        bins=[0, 20, 30, 40, 50, 100],
        labels=["<=20 Thn", "30 Thn", "40 Thn", "50 Thn", ">=60 Thn"],
        include_lowest=True,
    ).astype(str)

    # Credit risk tier
    df_trans["credit_risk_tier"] = pd.cut(
        df_trans["credit_risk_score"],
        bins=[-999, 0, 100, 180, 250, 999],
        labels=["Negatif (<=0)", "Rendah (1-100)", "Sedang (101-180)", "Tinggi (181-250)", "Sangat Tinggi (>250)"],
        include_lowest=True,
    ).astype(str)

    # Proposed credit limit tier
    df_trans["credit_limit_tier"] = np.select(
        [
            df_trans["proposed_credit_limit"] <= 250,
            df_trans["proposed_credit_limit"] <= 600,
            df_trans["proposed_credit_limit"] <= 1200,
            df_trans["proposed_credit_limit"] > 1200,
        ],
        [
            "Mikro (<=250)",
            "Menengah (251-600)",
            "Tinggi (601-1200)",
            "Ekspansi (>1200)",
        ],
        default="Lainnya",
    )

    # Velocity 6h tier
    df_trans["velocity_6h_tier"] = pd.cut(
        df_trans["velocity_6h"],
        bins=[-1, 3500, 5500, 8000, 100000],
        labels=["Rendah (<=3.5K)", "Sedang (3.5K-5.5K)", "Tinggi (5.5K-8K)", "Ekstrem (>8K)"],
    ).astype(object).fillna("Tidak Diketahui").astype(str)

    # Session length tier
    df_trans["session_length_tier"] = pd.cut(
        df_trans["session_length_in_minutes"],
        bins=[-1, 3, 6, 12, 1000],
        labels=["Sangat Singkat (<=3m)", "Normal (3-6m)", "Panjang (6-12m)", "Sangat Panjang (>12m)"],
    ).astype(object).fillna("Tidak Diketahui").astype(str)

    # Name-email similarity tier
    df_trans["name_email_sim_tier"] = pd.cut(
        df_trans["name_email_similarity"],
        bins=[-0.01, 0.25, 0.50, 0.75, 1.01],
        labels=["Sangat Rendah (<=0.25)", "Rendah (0.25-0.50)", "Sedang (0.50-0.75)", "Tinggi (>0.75)"],
    ).astype(str)

    # Readable binary flags
    df_trans["email_type_label"] = np.where(df_trans["email_is_free"] == 1, "Free Email", "Custom/Corporate Domain")
    df_trans["foreign_request_label"] = np.where(df_trans["foreign_request"] == 1, "Luar Negeri", "Domestik")
    df_trans["keep_alive_label"] = np.where(df_trans["keep_alive_session"] == 1, "Keep-Alive Aktif", "Keep-Alive Nonaktif")
    df_trans["has_other_cards_label"] = np.where(df_trans["has_other_cards"] == 1, "Punya Kartu Lain", "Tidak Punya Kartu Lain")
    df_trans["phone_home_label"] = np.where(df_trans["phone_home_valid"] == 1, "Telepon Rumah Valid", "Tidak Valid")
    df_trans["phone_mobile_label"] = np.where(df_trans["phone_mobile_valid"] == 1, "HP Valid", "HP Tidak Valid")
    df_trans["prev_address_label"] = np.where(df_trans["prev_address_months_count_is_missing_sentinel"] == 1, "Tanpa Riwayat Alamat Lama", "Ada Riwayat Alamat Lama")
    df_trans["bank_history_label"] = np.where(df_trans["bank_months_count_is_missing_sentinel"] == 1, "Tanpa Riwayat Bank", "Ada Riwayat Bank")

    # Composite empirical risk flag count (high-risk attributes observed in profiling/EDA)
    df_trans["risk_signal_count"] = (
        (df_trans["housing_status"] == "BA").astype("int8")
        + (df_trans["device_os"] == "windows").astype("int8")
        + (df_trans["credit_risk_score"] > 180).astype("int8")
        + (df_trans["proposed_credit_limit"] >= 1000).astype("int8")
        + (df_trans["keep_alive_session"] == 0).astype("int8")
        + (df_trans["has_other_cards"] == 0).astype("int8")
        + (df_trans["phone_home_valid"] == 0).astype("int8")
        + (df_trans["email_is_free"] == 1).astype("int8")
    )
    df_trans["risk_segment"] = np.select(
        [
            df_trans["risk_signal_count"] <= 2,
            df_trans["risk_signal_count"] <= 4,
            df_trans["risk_signal_count"] >= 5,
        ],
        ["Low Risk (0-2 Sinyal)", "Medium Risk (3-4 Sinyal)", "High Risk (>=5 Sinyal)"],
        default="Medium Risk (3-4 Sinyal)",
    )

    transformed_path = DATASET_DIR / "base_transformed.csv"
    df_trans.to_csv(transformed_path, index=False)

    # Dimension table: dim_month.csv (8 rows)
    dim_month = (
        df_trans.groupby(["month", "month_label", "month_period"], as_index=False)
        .agg(
            total_applications=("application_id", "count"),
            total_frauds=("fraud_bool", "sum"),
            total_credit_exposure=("proposed_credit_limit", "sum"),
            fraud_credit_exposure=("proposed_credit_limit", lambda s: s[df_trans.loc[s.index, "fraud_bool"] == 1].sum()),
        )
        .sort_values("month")
    )
    dim_month["fraud_rate_pct"] = (dim_month["total_frauds"] / dim_month["total_applications"] * 100).round(4)
    dim_month.to_csv(DATASET_DIR / "dim_month.csv", index=False)

    # Cross-variant benchmark summary table (48 rows: 6 variants x 8 months)
    variant_rows = []
    for fname in ["Base.csv", "Variant I.csv", "Variant II.csv", "Variant III.csv", "Variant IV.csv", "Variant V.csv"]:
        vdf = pd.read_csv(DATASET_DIR / fname, usecols=["month", "fraud_bool", "proposed_credit_limit", "credit_risk_score"])
        g = (
            vdf.groupby("month", as_index=False)
            .agg(
                applications=("fraud_bool", "count"),
                frauds=("fraud_bool", "sum"),
                avg_credit_risk=("credit_risk_score", "mean"),
                total_proposed_limit=("proposed_credit_limit", "sum"),
            )
        )
        g["dataset_variant"] = fname.replace(".csv", "")
        g["month_label"] = "Bulan " + g["month"].astype(str)
        g["fraud_rate_pct"] = (g["frauds"] / g["applications"] * 100).round(4)
        g["avg_credit_risk"] = g["avg_credit_risk"].round(2)
        variant_rows.append(g)
        del vdf
    df_variant_bench = pd.concat(variant_rows, ignore_index=True)
    df_variant_bench.to_csv(DATASET_DIR / "variant_monthly_benchmark.csv", index=False)

    # Validation summary
    validation = {
        "cleaning": cleaning_log,
        "cleaned_rows": int(len(df_clean)),
        "cleaned_cols": int(df_clean.shape[1]),
        "transformed_rows": int(len(df_trans)),
        "transformed_cols": int(df_trans.shape[1]),
        "reconciliation": {
            "raw_fraud_sum": int(df_raw["fraud_bool"].sum()),
            "cleaned_fraud_sum": int(df_clean["fraud_bool"].sum()),
            "transformed_fraud_sum": int(df_trans["fraud_bool"].sum()),
            "raw_proposed_credit_limit_sum": float(df_raw["proposed_credit_limit"].sum()),
            "transformed_proposed_credit_limit_sum": float(df_trans["proposed_credit_limit"].sum()),
            "exact_match": bool(
                df_raw["fraud_bool"].sum() == df_trans["fraud_bool"].sum()
                and len(df_raw) == len(df_trans)
            ),
        },
        "risk_segment_summary": (
            df_trans.groupby("risk_segment", as_index=False)
            .agg(applications=("application_id", "count"), frauds=("fraud_bool", "sum"))
            .assign(fraud_rate_pct=lambda x: (x["frauds"] / x["applications"] * 100).round(4))
            .to_dict(orient="records")
        ),
    }
    OUT_VALIDATION.write_text(json.dumps(validation, indent=2), encoding="utf-8")
    print("Cleaning & Transformation complete.")
    print("Reconciliation exact_match:", validation["reconciliation"]["exact_match"])
    print("Risk segments:", validation["risk_segment_summary"])


if __name__ == "__main__":
    build_cleaned_and_transformed()
