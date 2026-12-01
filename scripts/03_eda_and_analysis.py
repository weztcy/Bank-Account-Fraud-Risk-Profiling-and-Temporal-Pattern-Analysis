import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

OUT_JSON = Path("scripts/analysis_results.json")


def cohens_d(a: np.ndarray, b: np.ndarray) -> float:
    na, nb = len(a), len(b)
    if na < 2 or nb < 2:
        return 0.0
    va, vb = np.var(a, ddof=1), np.var(b, ddof=1)
    pooled = np.sqrt(((na - 1) * va + (nb - 1) * vb) / (na + nb - 2))
    return float((np.mean(a) - np.mean(b)) / pooled) if pooled > 0 else 0.0


def cramers_v(chi2: float, n: int, r: int, k: int) -> float:
    min_dim = min(r - 1, k - 1)
    if min_dim <= 0 or n <= 0:
        return 0.0
    return float(np.sqrt(chi2 / (n * min_dim)))


def group_fraud_table(df: pd.DataFrame, col: str, order=None) -> list:
    total_apps = len(df)
    total_frauds = int(df["fraud_bool"].sum())
    g = (
        df.groupby(col, as_index=False)
        .agg(
            applications=("application_id", "count"),
            frauds=("fraud_bool", "sum"),
            avg_credit_risk=("credit_risk_score", "mean"),
            avg_credit_limit=("proposed_credit_limit", "mean"),
            total_credit_exposure=("proposed_credit_limit", "sum"),
            fraud_credit_exposure=("proposed_credit_limit", lambda s: s[df.loc[s.index, "fraud_bool"] == 1].sum()),
        )
    )
    g["app_share_pct"] = (g["applications"] / total_apps * 100).round(2)
    g["fraud_share_pct"] = (g["frauds"] / total_frauds * 100).round(2)
    g["fraud_rate_pct"] = (g["frauds"] / g["applications"] * 100).round(4)
    g["lift_vs_baseline"] = (g["fraud_rate_pct"] / (total_frauds / total_apps * 100)).round(2)
    g["avg_credit_risk"] = g["avg_credit_risk"].round(2)
    g["avg_credit_limit"] = g["avg_credit_limit"].round(2)
    if order:
        cat_type = pd.CategoricalDtype(categories=order, ordered=True)
        g[col] = g[col].astype(cat_type)
        g = g.sort_values(col)
        g[col] = g[col].astype(str)
    else:
        g = g.sort_values("fraud_rate_pct", ascending=False)
    return g.to_dict(orient="records")


def run_analysis():
    df = pd.read_csv("dataset/base_transformed.csv")
    total_apps = int(len(df))
    total_frauds = int(df["fraud_bool"].sum())
    baseline_rate = total_frauds / total_apps * 100.0
    total_exposure = float(df["proposed_credit_limit"].sum())
    fraud_exposure = float(df.loc[df["fraud_bool"] == 1, "proposed_credit_limit"].sum())

    results = {
        "kpis": {
            "total_applications": total_apps,
            "total_frauds": total_frauds,
            "total_non_frauds": total_apps - total_frauds,
            "fraud_rate_pct": round(baseline_rate, 4),
            "total_proposed_credit_exposure": round(total_exposure, 2),
            "fraud_credit_exposure": round(fraud_exposure, 2),
            "fraud_exposure_share_pct": round(fraud_exposure / total_exposure * 100, 4),
            "avg_proposed_limit_all": round(float(df["proposed_credit_limit"].mean()), 2),
            "avg_proposed_limit_fraud": round(float(df.loc[df["fraud_bool"] == 1, "proposed_credit_limit"].mean()), 2),
            "avg_proposed_limit_non_fraud": round(float(df.loc[df["fraud_bool"] == 0, "proposed_credit_limit"].mean()), 2),
            "avg_credit_risk_all": round(float(df["credit_risk_score"].mean()), 2),
            "avg_credit_risk_fraud": round(float(df.loc[df["fraud_bool"] == 1, "credit_risk_score"].mean()), 2),
            "avg_credit_risk_non_fraud": round(float(df.loc[df["fraud_bool"] == 0, "credit_risk_score"].mean()), 2),
            "avg_customer_age_fraud": round(float(df.loc[df["fraud_bool"] == 1, "customer_age"].mean()), 2),
            "avg_customer_age_non_fraud": round(float(df.loc[df["fraud_bool"] == 0, "customer_age"].mean()), 2),
        },
        "temporal_monthly": group_fraud_table(df, "month", order=[0, 1, 2, 3, 4, 5, 6, 7]),
        "segments": {
            "housing_status": group_fraud_table(df, "housing_status"),
            "device_os": group_fraud_table(df, "device_os"),
            "employment_status": group_fraud_table(df, "employment_status"),
            "payment_type": group_fraud_table(df, "payment_type"),
            "source": group_fraud_table(df, "source"),
            "age_group": group_fraud_table(df, "age_group", order=["<=20 Thn", "30 Thn", "40 Thn", "50 Thn", ">=60 Thn"]),
            "income_tier": group_fraud_table(df, "income_tier", order=["Rendah (0.1-0.3)", "Menengah (0.4-0.6)", "Tinggi (0.7-0.9)"]),
            "credit_risk_tier": group_fraud_table(df, "credit_risk_tier", order=["Negatif (<=0)", "Rendah (1-100)", "Sedang (101-180)", "Tinggi (181-250)", "Sangat Tinggi (>250)"]),
            "credit_limit_tier": group_fraud_table(df, "credit_limit_tier", order=["Mikro (<=250)", "Menengah (251-600)", "Tinggi (601-1200)", "Ekspansi (>1200)"]),
            "velocity_6h_tier": group_fraud_table(df, "velocity_6h_tier", order=["Rendah (<=3.5K)", "Sedang (3.5K-5.5K)", "Tinggi (5.5K-8K)", "Ekstrem (>8K)", "Tidak Diketahui"]),
            "session_length_tier": group_fraud_table(df, "session_length_tier", order=["Sangat Singkat (<=3m)", "Normal (3-6m)", "Panjang (6-12m)", "Sangat Panjang (>12m)", "Tidak Diketahui"]),
            "name_email_sim_tier": group_fraud_table(df, "name_email_sim_tier", order=["Sangat Rendah (<=0.25)", "Rendah (0.25-0.50)", "Sedang (0.50-0.75)", "Tinggi (>0.75)"]),
            "risk_segment": group_fraud_table(df, "risk_segment", order=["Low Risk (0-2 Sinyal)", "Medium Risk (3-4 Sinyal)", "High Risk (>=5 Sinyal)"]),
            "email_type_label": group_fraud_table(df, "email_type_label"),
            "foreign_request_label": group_fraud_table(df, "foreign_request_label"),
            "keep_alive_label": group_fraud_table(df, "keep_alive_label"),
            "has_other_cards_label": group_fraud_table(df, "has_other_cards_label"),
            "phone_home_label": group_fraud_table(df, "phone_home_label"),
            "phone_mobile_label": group_fraud_table(df, "phone_mobile_label"),
            "prev_address_label": group_fraud_table(df, "prev_address_label"),
            "bank_history_label": group_fraud_table(df, "bank_history_label"),
        },
        "correlations_with_fraud": [],
        "statistical_tests": {"numeric_mann_whitney_and_cohens_d": [], "categorical_chi_square": []},
        "cross_tab_high_risk": [],
    }

    # Correlations (point-biserial / Pearson with fraud_bool)
    num_features = [
        "income", "name_email_similarity", "prev_address_months_count", "current_address_months_count",
        "customer_age", "days_since_request", "intended_balcon_amount", "zip_count_4w",
        "velocity_6h", "velocity_24h", "velocity_4w", "bank_branch_count_8w",
        "date_of_birth_distinct_emails_4w", "credit_risk_score", "email_is_free",
        "phone_home_valid", "phone_mobile_valid", "bank_months_count", "has_other_cards",
        "proposed_credit_limit", "foreign_request", "session_length_in_minutes",
        "keep_alive_session", "device_distinct_emails_8w", "month", "risk_signal_count",
    ]
    fraud_mask = df["fraud_bool"] == 1
    for col in num_features:
        valid = df[[col, "fraud_bool"]].dropna()
        r_val, p_val = stats.pearsonr(valid[col], valid["fraud_bool"])
        f_vals = valid.loc[valid["fraud_bool"] == 1, col].values
        nf_vals = valid.loc[valid["fraud_bool"] == 0, col].values
        u_stat, u_p = stats.mannwhitneyu(f_vals, nf_vals, alternative="two-sided")
        d_val = cohens_d(f_vals, nf_vals)
        results["correlations_with_fraud"].append({
            "feature": col,
            "pearson_r": round(float(r_val), 5),
            "abs_pearson_r": round(abs(float(r_val)), 5),
            "p_value": float(p_val),
        })
        results["statistical_tests"]["numeric_mann_whitney_and_cohens_d"].append({
            "feature": col,
            "fraud_mean": round(float(np.mean(f_vals)), 4),
            "non_fraud_mean": round(float(np.mean(nf_vals)), 4),
            "fraud_median": round(float(np.median(f_vals)), 4),
            "non_fraud_median": round(float(np.median(nf_vals)), 4),
            "cohens_d": round(d_val, 4),
            "mann_whitney_p": float(u_p),
        })
    results["correlations_with_fraud"].sort(key=lambda x: x["abs_pearson_r"], reverse=True)
    results["statistical_tests"]["numeric_mann_whitney_and_cohens_d"].sort(
        key=lambda x: abs(x["cohens_d"]), reverse=True
    )

    # Chi-square tests for categorical variables
    cat_features = [
        "housing_status", "device_os", "employment_status", "payment_type", "source",
        "email_type_label", "foreign_request_label", "keep_alive_label", "has_other_cards_label",
        "phone_home_label", "phone_mobile_label", "prev_address_label", "bank_history_label",
        "risk_segment",
    ]
    for col in cat_features:
        ct = pd.crosstab(df[col], df["fraud_bool"])
        chi2, p_val, dof, _ = stats.chi2_contingency(ct)
        cv = cramers_v(float(chi2), total_apps, ct.shape[0], ct.shape[1])
        results["statistical_tests"]["categorical_chi_square"].append({
            "feature": col,
            "chi2": round(float(chi2), 2),
            "dof": int(dof),
            "p_value": float(p_val),
            "cramers_v": round(cv, 5),
        })
    results["statistical_tests"]["categorical_chi_square"].sort(key=lambda x: x["cramers_v"], reverse=True)

    # Top high-risk intersections: housing_status x device_os
    cross = (
        df.groupby(["housing_status", "device_os"], as_index=False)
        .agg(applications=("application_id", "count"), frauds=("fraud_bool", "sum"))
        .assign(
            fraud_rate_pct=lambda x: (x["frauds"] / x["applications"] * 100).round(4),
            fraud_share_pct=lambda x: (x["frauds"] / total_frauds * 100).round(2),
        )
        .sort_values("frauds", ascending=False)
        .head(12)
    )
    results["cross_tab_high_risk"] = cross.to_dict(orient="records")

    # Monthly trend of housing_status == BA and device_os == windows
    monthly_drivers = (
        df.groupby("month", as_index=False)
        .agg(
            apps=("application_id", "count"),
            frauds=("fraud_bool", "sum"),
            ba_share_pct=("housing_status", lambda s: round((s == "BA").mean() * 100, 2)),
            windows_share_pct=("device_os", lambda s: round((s == "windows").mean() * 100, 2)),
            avg_credit_risk=("credit_risk_score", lambda s: round(s.mean(), 2)),
            avg_proposed_limit=("proposed_credit_limit", lambda s: round(s.mean(), 2)),
        )
    )
    monthly_drivers["fraud_rate_pct"] = (monthly_drivers["frauds"] / monthly_drivers["apps"] * 100).round(4)
    results["monthly_driver_shift"] = monthly_drivers.to_dict(orient="records")

    OUT_JSON.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print("Analysis complete. KPIs:", json.dumps(results["kpis"], indent=2))


if __name__ == "__main__":
    run_analysis()
