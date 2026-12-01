# Bank Account Fraud Risk Profiling and Temporal Pattern Analysis

![Project Banner](screenshots/banner.webp)

![Project Type](https://img.shields.io/badge/Project_Type-Hybrid_Analytics-blue)
![Primary Language](https://img.shields.io/badge/Primary_Language-Python_%7C_DAX_%7C_M-blue)
![Analytics Tools](https://img.shields.io/badge/Analytics_Tools-Power_BI_%7C_SciPy-orange)
![Data Processing](https://img.shields.io/badge/Data_Processing-Pandas_%7C_NumPy_%7C_Power_Query-informational)
![Visualization Tools](https://img.shields.io/badge/Visualization_Tools-Power_BI_Charts_%7C_Matplotlib-purple)
![Dashboard Platform](https://img.shields.io/badge/Dashboard_Platform-Power_BI_Desktop-orange)
![Dataset Format](https://img.shields.io/badge/Dataset_Format-CSV_%2F_PBIP-green)
![Project Status](https://img.shields.io/badge/Project_Status-Completed-success)
![Project Year](https://img.shields.io/badge/Project_Year-2026-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Project Overview

This hybrid Data Analytics project investigates digital bank account opening fraud across 1,000,000 individual applications (`Base.csv`) and benchmarks temporal stability against five synthetic shift variants (`Variant I`–`Variant V`, totaling 6,000,000 records) from the NeurIPS 2022 Bank Account Fraud (BAF) suite. By combining Python-based data profiling, sentinel-value remediation, non-parametric statistical testing, and multi-signal composite risk engineering with a Star Schema Power BI semantic model (`PBIP`), the project isolates high-concentration fraud profiles and surfaces temporal drift across eight observation months. The deliverable equips risk, underwriting, and onboarding teams with an interactive single-page dark-mode Power BI dashboard, reconciled DAX measures, and an executive 15-slide presentation.

## Business Understanding

Digital onboarding accelerates customer acquisition while expanding exposure to synthetic identity abuse, disposable email registrations, automated device submissions, and inflated initial credit limit requests. Because confirmed fraud represents an extreme minority class (`1.1029%` prevalence, or `11,029` out of `1,000,000` applications), uniform manual review wastes operational capacity on low-risk applicants while static screening rules risk lagging behind shifting attacker behavior.

- **Unmapped Multi-Attribute Risk Concentration**: Risk teams lacked a consolidated empirical profile linking anonymized housing, employment, payment, credit score, requested credit limit, and device telemetry signals to fraud concentration and credit exposure.
- **Temporal Escalation (Drift)**: Fraud incidence in `Base.csv` rose by `+68.6%` relatively from Month 2 (`0.8746%`) to Month 7 (`1.4746%`), while `Variant III`–`Variant V` exhibited earlier spikes in Months 3–4 (`1.36%`–`1.57%`).
- **Core Analytical Objectives**: Quantify baseline fraud rate and proposed credit limit exposure; identify highest-lift demographic, financial, and digital drivers; evaluate monthly temporal drift across variants; and operationalize an empirical composite `risk_segment` inside an interactive Power BI dashboard.
- **Scope & Analytical Boundaries**: Anonymized categorical codes (`BA`–`BG`, `CA`–`CG`, `AA`–`AE`) and relative month indices (`0`–`7`) are analyzed strictly as descriptive statistical associations rather than causal relationships or post-origination charge-off losses.

## Dataset & Data Sources

The analytical foundation originates from the NeurIPS 2022 Bank Account Fraud (BAF) Tabular Dataset Suite, consisting of one primary population (`Base.csv`) and five controlled dataset-shift variants (`Variant I.csv`–`Variant V.csv`), alongside processed Star Schema tables engineered for Power BI. Because the raw, cleaned, and transformed application-level CSV files exceed GitHub's 100 MB file limit (`203 MB`–`527 MB`), they are excluded from Git tracking via `.gitignore`, while the aggregated dimension and benchmark CSVs (`dim_month.csv`, `variant_monthly_benchmark.csv`) and validation outputs are versioned in the repository.

| Dataset | Source | Period | Rows | Columns | Format |
| :--- | :--- | :--- | ---: | ---: | :--- |
| `dataset/Base.csv` | NeurIPS 2022 BAF Suite (Raw Primary) | Month 0–7 | 1,000,000 | 32 | CSV (local / gitignored) |
| `dataset/Variant I.csv` – `Variant V.csv` | NeurIPS 2022 BAF Suite (Shift Variants) | Month 0–7 | 5,000,000 (1M each) | 32–34 | CSV (local / gitignored) |
| `dataset/base_cleaned.csv` | Python Cleaning Pipeline (`02_clean_and_transform.py`) | Month 0–7 | 1,000,000 | 41 | CSV (local / gitignored) |
| `dataset/base_transformed.csv` | Python Star Schema Fact Table | Month 0–7 | 1,000,000 | 60 | CSV (local / gitignored) |
| [dim_month.csv](dataset/dim_month.csv) | Python Monthly Dimension Aggregation | Month 0–7 | 8 | 8 | CSV |
| [variant_monthly_benchmark.csv](dataset/variant_monthly_benchmark.csv) | Python Cross-Variant Monthly Benchmark | Month 0–7 | 48 | 8 | CSV |

## Tech Stack

| Category | Technology | Purpose |
| :--- | :--- | :--- |
| Programming Language | Python | Automated profiling, data cleaning, feature engineering, statistical testing, and EDA visualization |
| Data Processing | Pandas, NumPy | Vectorized sentinel handling, binning tiers, composite risk-signal scoring, and table aggregations |
| Statistical Analysis | SciPy | Mann-Whitney U tests, point-biserial Pearson correlation, Chi-Square tests, Cohen's d, and Cramér's V |
| BI Modeling & Transformation | Power BI Desktop, Power Query M | Star Schema semantic modeling (`PBIP`/`TMDL`) and typed CSV ingestion queries |
| Semantic Metrics | DAX | Reconciled KPI measures (`Total Applications`, `Fraud Rate`, `Risk Lift`, `Fraud Credit Exposure`) |
| Visualization & Design | Power BI Charts, Matplotlib, Canva | Single-page dark-mode executive dashboard (`DarkRiskTheme.json`), EDA figures, and 15-slide deck |

## Analytical Workflow

The project follows the standardized 10-stage analytical workflow, with full technical documentation preserved inside `reports/`.

| No. | Workflow | Status | Documentation |
| :---: | :--- | :--- | :--- |
| 1 | Business Understanding | Mandatory (Completed) | [01. Business Understanding.md](reports/01.%20Business%20Understanding.md) |
| 2 | Data Understanding & Inspection | Mandatory (Completed) | [02. Data Understanding.md](reports/02.%20Data%20Understanding.md) |
| 3 | Data Profiling & Quality Assessment | Mandatory (Completed) | [03. Data Profiling & Quality Assessment.md](reports/03.%20Data%20Profiling%20%26%20Quality%20Assessment.md) |
| 4 | Data Cleaning | Conditional (Performed) | [04. Data Cleaning.md](reports/04.%20Data%20Cleaning.md) |
| 5 | Data Transformation & Preparation | Conditional (Performed) | [05. Data Transformation.md](reports/05.%20Data%20Transformation.md) |
| 6 | Exploratory Data Analysis (EDA) | Mandatory (Completed) | [06. Exploratory Data Analysis (EDA).md](reports/06.%20Exploratory%20Data%20Analysis%20%28EDA%29.md) |
| 7 | Statistical Analysis | Conditional (Performed) | [07. Data Analysis.md](reports/07.%20Data%20Analysis.md) |
| 8 | Data Visualization | Mandatory (Completed) | [08. Data Visualization.md](reports/08.%20Data%20Visualization.md) |
| 9 | Insight Generation & Interpretation | Mandatory (Completed) | [09. Business Insights & Recommendations.md](reports/09.%20Business%20Insights%20%26%20Recommendations.md) |
| 10 | Reporting & Business Recommendation | Mandatory (Completed) | [10. Data Analysis Presentation.md](reports/10.%20Data%20Analysis%20Presentation.md) |

## Data Cleaning

Although `Base.csv` contains zero physical `NaN` cells and zero exact duplicate rows across all 1,000,000 records, profiling revealed implicit missingness encoded as `-1` sentinels, synthetic noise in velocity and balance-transfer fields, a zero-variance column (`device_fraud_count`), and no primary key. All cleaning steps preserve 100% of rows (`1,000,000`), fraud cases (`11,029`), and total proposed credit limits (`515,851,010.0`), verified in [cleaning_transformation_validation.json](scripts/cleaning_transformation_validation.json).

| Column / Target | Issue Identified | Affected Rows | Cleaning Action |
| :--- | :--- | ---: | :--- |
| `prev_address_months_count` | Sentinel `-1` missing indicator | 712,920 (71.29%) | Replaced `-1` with `NaN`; added `prev_address_months_count_is_missing_sentinel` |
| `bank_months_count` | Sentinel `-1` missing indicator | 253,635 (25.36%) | Replaced `-1` with `NaN`; added `bank_months_count_is_missing_sentinel` |
| `current_address_months_count` | Sentinel `-1` missing indicator | 4,254 (0.43%) | Replaced `-1` with `NaN`; added `current_address_months_count_is_missing_sentinel` |
| `session_length_in_minutes` | Sentinel `-1` telemetry gap | 2,015 (0.20%) | Replaced `-1` with `NaN`; added `session_length_in_minutes_is_missing_sentinel` |
| `device_distinct_emails_8w` | Sentinel `-1` telemetry gap | 359 (0.04%) | Replaced `-1` with `NaN`; added `device_distinct_emails_8w_is_missing_sentinel` |
| `velocity_6h` | Negative synthetic noise (`< 0`) | 44 (0.0044%) | Set `< 0` values to `NaN`; recorded `velocity_6h_was_negative` flag |
| `intended_balcon_amount` | Negative non-transfer noise (`< 0`) | 742,523 (74.25%) | Retained raw column; added `has_intended_balcon` and `intended_balcon_amount_clean` |
| `device_fraud_count` | Zero variance (`0` across all rows) | 1,000,000 (100%) | Kept in `base_cleaned.csv`; excluded from `base_transformed.csv` |

1. Retain `dataset/Base.csv` strictly read-only and insert a deterministic `application_id` (`1`–`1,000,000`) as the primary fact key.
2. Convert `-1` sentinels across five duration/count columns to `NaN` while preserving companion binary indicator flags so missingness signals remain analyzable without biasing averages.
3. Strip leading/trailing whitespace across all five categorical string fields (`payment_type`, `employment_status`, `housing_status`, `source`, `device_os`).
4. Preserve extreme high-credit-limit and high-credit-risk-score observations rather than removing statistical IQR outliers, because those extremes carry primary fraud concentration.

## Data Transformation & Preparation

Using [02_clean_and_transform.py](scripts/02_clean_and_transform.py) and replicated in [power_query_m_scripts.m](scripts/power_query_m_scripts.m), the cleaned dataset was enriched from 41 to 60 columns (`base_transformed.csv`) and paired with two aggregated companion tables for Star Schema modeling in Power BI.

| Output / Feature Group | Structure & Logic | Purpose in Model |
| :--- | :--- | :--- |
| Temporal Labels (`month_label`, `month_period`) | `Bulan 0`–`Bulan 7`; `Periode Awal (M0-M3)` vs `Periode Akhir (M4-M7)` | Ordered monthly axis and half-period drift comparison |
| Numeric Risk Tiers (7 Binned Features) | `income_tier`, `age_group`, `credit_risk_tier`, `credit_limit_tier`, `velocity_6h_tier`, `session_length_tier`, `name_email_sim_tier` | Discrete ordinal segmentation for bar/column risk visuals |
| Descriptive Binary Labels (8 Flags) | Human-readable text labels for email domain, foreign request, keep-alive, other cards, phones, and address/bank history | Clean slicer and legend filtering in Power BI |
| Composite Index (`risk_signal_count`, `risk_segment`) | Sum of 8 empirical risk flags (`0`–`8`): `Low Risk (0-2)`, `Medium Risk (3-4)`, `High Risk (>=5)` | High-precision triage isolating 63.62% of fraud in 17.42% of volume |
| Dimension & Benchmark Tables | `dim_month.csv` (8 rows) & `variant_monthly_benchmark.csv` (48 rows) | Many-to-one date bridge and cross-variant drift comparison without row duplication |

1. Engineer seven deterministic tier columns (`credit_risk_tier`, `credit_limit_tier`, `age_group`, `income_tier`, `velocity_6h_tier`, `session_length_tier`, `name_email_sim_tier`) using fixed domain thresholds.
2. Compute `risk_signal_count` across eight high-risk conditions (`housing_status == "BA"`, `device_os == "windows"`, `credit_risk_score > 180`, `proposed_credit_limit >= 1000`, `keep_alive_session == 0`, `has_other_cards == 0`, `phone_home_valid == 0`, `email_is_free == 1`) and map applications into `Low Risk`, `Medium Risk`, and `High Risk`.
3. Aggregate `dim_month.csv` at grain `month` and compute `variant_monthly_benchmark.csv` across `Base` and `Variant I`–`Variant V` separately to prevent inflating baseline prevalence.

## Statistical Analysis

Because the dataset contains $N = 1,000,000$ observations and skewed numeric distributions, hypothesis testing in [03_eda_and_analysis.py](scripts/03_eda_and_analysis.py) pairs non-parametric Mann-Whitney U and Chi-Square tests with effect-size metrics (**Cohen's d** and **Cramér's V**) rather than relying on $p$-values alone. All statistical outputs are stored in [analysis_results.json](scripts/analysis_results.json).

| Feature | Test Applied | Fraud vs Non-Fraud / DoF | Effect Size | Interpretation |
| :--- | :--- | :--- | :--- | :--- |
| `risk_signal_count` | Mann-Whitney U + Cohen's d | Mean `5.09` vs `3.20` | `d = +1.3368` | Very large separation between fraud and non-fraud |
| `credit_risk_score` | Mann-Whitney U + Cohen's d | Mean `177.59` vs `130.47` | `d = +0.6779` | Medium-large upward shift in fraud credit risk scores |
| `proposed_credit_limit` | Mann-Whitney U + Cohen's d | Mean `833.99` vs `512.30` | `d = +0.6614` | Medium-large upward shift in requested credit limits |
| `customer_age` | Mann-Whitney U + Cohen's d | Mean `40.86` vs `33.61` | `d = +0.6040` | Medium separation; older cohorts show higher fraud rates |
| `keep_alive_session` | Mann-Whitney U + Cohen's d | Mean `0.3416` vs `0.5796` | `d = -0.4822` | Medium negative association (`keep_alive = 0` elevates risk) |
| `risk_segment` | Chi-Square ($\chi^2 = 17,079.51$) | DoF `2` ($p < 10^{-300}$) | `V = 0.13069` | Strongest categorical association in the dataset |
| `housing_status` | Chi-Square ($\chi^2 = 13,202.79$) | DoF `6` ($p < 10^{-300}$) | `V = 0.11490` | Strongest single raw categorical risk driver (`BA` = `3.75%`) |
| `device_os` | Chi-Square ($\chi^2 = 6,478.95$) | DoF `4` ($p < 10^{-300}$) | `V = 0.08049` | Strong telemetry differentiator (`windows` = `2.47%`) |

```python
# Excerpt from scripts/03_eda_and_analysis.py (lines 122-166)
for col in num_features:
    valid = df[[col, "fraud_bool"]].dropna()
    r_val, p_val = stats.pearsonr(valid[col], valid["fraud_bool"])
    f_vals = valid.loc[valid["fraud_bool"] == 1, col].values
    nf_vals = valid.loc[valid["fraud_bool"] == 0, col].values
    u_stat, u_p = stats.mannwhitneyu(f_vals, nf_vals, alternative="two-sided")
    d_val = cohens_d(f_vals, nf_vals)

for col in cat_features:
    ct = pd.crosstab(df[col], df["fraud_bool"])
    chi2, p_val, dof, _ = stats.chi2_contingency(ct)
    cv = cramers_v(float(chi2), total_apps, ct.shape[0], ct.shape[1])
```

## Data Dictionary

Key fields modeled in `Fact_Applications` (`base_transformed.csv`), `Dim_Month` (`dim_month.csv`), and `Variant_Benchmark` (`variant_monthly_benchmark.csv`):

| Field | Data Type | Description |
| :--- | :--- | :--- |
| `application_id` | Integer (`Int64`) | Deterministic unique key (`1` to `1,000,000`) generated during cleaning |
| `fraud_bool` | Binary (`0`/`1`) | Confirmed fraud target label (`1` = fraud, `0` = legitimate application) |
| `month` | Integer (`0`–`7`) | Non-calendar relative observation month index connecting fact and dimension tables |
| `customer_age` | Integer (`10`–`90`) | Applicant age bucketed in 10-year increments |
| `income` | Decimal (`0.1`–`0.9`) | Normalized annual income decile |
| `credit_risk_score` | Integer (`-170`–`389`) | Internal credit risk score (`credit_risk_tier` groups into 5 risk bands) |
| `proposed_credit_limit` | Decimal (`190`–`2100`) | Initial credit limit requested by the applicant (`credit_limit_tier` groups into 4 bands) |
| `housing_status` | String (`BA`–`BG`) | Anonymized applicant housing category code |
| `employment_status` | String (`CA`–`CG`) | Anonymized applicant employment category code |
| `payment_type` | String (`AA`–`AE`) | Anonymized payment method category code |
| `device_os` | String | Device operating system (`windows`, `macintosh`, `linux`, `other`, `x11`) |
| `name_email_similarity` | Decimal (`0`–`1`) | Lexical similarity score between applicant name and email address |
| `keep_alive_session` | Binary (`0`/`1`) | Session persistence preference (`0` = disabled, `1` = enabled) |
| `has_other_cards` | Binary (`0`/`1`) | Indicator of whether the applicant holds another card with the bank |
| `foreign_request` | Binary (`0`/`1`) | Indicator of whether the request originated from a foreign country |
| `velocity_6h` | Decimal | Application velocity within a 6-hour rolling window (44 negative noise rows set to `NaN`) |
| `risk_signal_count` | Integer (`0`–`8`) | Engineered composite count of high-risk flags triggered per application |
| `risk_segment` | String | Composite triage tier: `Low Risk (0-2)`, `Medium Risk (3-4)`, or `High Risk (>=5)` |

## Data Pipeline & ETL

The end-to-end analytical pipeline extracts raw records from the six NeurIPS 2022 BAF CSV files, validates data quality and statistical distributions in Python, materializes Star Schema CSVs, and compiles a native Power BI Project (`PBIP`) whose DAX measures are cross-checked against Python outputs via Analysis Services (`scripts/dax_validation.json`).

```mermaid
flowchart LR
    A["Raw CSV Suite<br/>(Base + Variants I-V, 6M rows)"] --> B["01_profile_datasets.py<br/>(profiling_summary.json)"]
    B --> C["02_clean_and_transform.py<br/>(Sentinel & Noise Remediation)"]
    C --> D["Star Schema CSVs<br/>(base_transformed, dim_month,<br/>variant_monthly_benchmark)"]
    D --> E["03_eda_and_analysis.py<br/>(analysis_results.json)"]
    D --> F["Power Query M & TMDL<br/>(Semantic Model + DAX)"]
    F --> G["Power BI PBIP Dashboard<br/>(dax_validation.json Verified)"]
```

1. **Profiling (`01_profile_datasets.py`)**: Scans all 6,000,000 rows across `Base.csv` and `Variant I`–`V` to inventory schemas, duplicates, `-1` sentinels, IQR outliers, and monthly baselines.
2. **Cleaning & Star Schema Build (`02_clean_and_transform.py`)**: Remediates `-1` sentinels and negative noise without row loss, engineers 7 risk tiers and `risk_segment`, and outputs `base_cleaned.csv`, `base_transformed.csv`, `dim_month.csv`, and `variant_monthly_benchmark.csv` with 100% numeric reconciliation (`cleaning_transformation_validation.json`).
3. **Statistical Validation (`03_eda_and_analysis.py`)**: Executes group aggregations, cross-tabulations (`housing_status x device_os`), Pearson correlations, Mann-Whitney U, Cohen's d, Chi-Square, and Cramér's V into `analysis_results.json`.
4. **Semantic Model & PBIP Dashboard (`power_query_m_scripts.m`, `dax_measures.dax`)**: Defines the 3-table Power BI model (`Fact_Applications`, `Dim_Month`, `Variant_Benchmark`), applies `DarkRiskTheme.json`, and renders 17 visuals on `ReportSectionMain` with reconciled DAX measures (`dax_validation.json`).

## Dashboard

The single-page dark-mode Power BI executive dashboard (`1600 x 900`, `DarkRiskTheme.json`) provides risk committees, fraud analysts, and credit policy teams with immediate visibility into overall fraud exposure, monthly drift, categorical and credit-tier risk drivers, and composite segment efficiency.

![Power BI Fraud Risk Dashboard](dashboard/exports/dashboard_power_bi_16x9.png)

The dashboard canvas is organized into five horizontal rows: a header bar paired with three global dropdown slicers at the top, five headline KPI cards beneath it, three primary analytical charts across the middle (monthly combo trend, housing status bar chart, and device OS bar chart), three deeper risk-stratification visuals below (credit risk tier, credit limit tier, and the composite `risk_segment` summary matrix), and a bottom insight-and-recommendation summary bar.

**Key Performance Indicators (KPIs):**
- **Total Applications (`[Total Applications]`)**: `1,000,000` total digital bank account applications evaluated in `Base.csv`.
- **Total Fraud Cases (`[Total Fraud Cases]`)**: `11,029` confirmed fraudulent applications (`SUM(Fact_Applications[fraud_bool])`).
- **Fraud Rate (`[Fraud Rate]`)**: `1.10%` (`1.1029%` exact baseline) benchmarked dynamically across slices via `[Risk Lift]`.
- **Fraud Credit Exposure (`[Fraud Credit Exposure]`)**: `9,198,040` total `proposed_credit_limit` requested by fraudulent applicants (`1.7831%` of `515,851,010` total exposure).
- **Avg Credit Limit Fraud (`[Avg Credit Limit Fraud]`)**: `834` (`833.99` exact) average requested limit among fraud cases versus `512.30` for non-fraud (`+62.8%`).

**Interactive Features & Slicers:**
- **Global Dropdown Slicers**: Dynamic filtering by observation month (`Dim_Month[month_label]`), composite risk tier (`Fact_Applications[risk_segment]`), and device operating system (`Fact_Applications[device_os]`).
- **Star Schema Cross-Filtering**: Single-direction many-to-one filtering from `Dim_Month[month]` to `Fact_Applications[month]` plus interactive cross-highlighting across all charts and the `risk_segment` table.

**Deliverable & Access Links:**
- **Power BI Project Entry Point**: [Bank_Account_Fraud_Analysis.pbip](dashboard/Bank_Account_Fraud_Analysis.pbip)
- **DAX Measures Definition**: [dax_measures.dax](scripts/dax_measures.dax)
- **Power Query M Scripts**: [power_query_m_scripts.m](scripts/power_query_m_scripts.m)

## Data Visualizations

The analytical narrative and empirical findings are presented through 15 structured presentation slides stored in `screenshots/` (`Slide 01.webp` through `Slide 15.webp`), covering executive context, data quality, statistical methodology, segment risk drivers, temporal drift, and prioritized action plans.

### Slide 01 — Cover Slide: Bank Account Fraud Risk Profiling and Temporal Pattern Analysis

![Slide 01 — Cover Slide: Bank Account Fraud Risk Profiling and Temporal Pattern Analysis](screenshots/Slide%2001.webp)

The opening cover slide establishes the project title, scope (`NeurIPS 2022 BAF`, `Base.csv`, `Month 0–7`), and scale of `1,000,000` analyzed bank account applications. It sets the visual dark-mode analytical theme used consistently across the executive presentation and Power BI deliverable.

### Slide 02 — Executive Summary

![Slide 02 — Executive Summary](screenshots/Slide%2002.webp)

The executive summary consolidates headline metrics showing that `11,029` fraud cases (`1.1029%`) drive `9.20M` (`1.7831%`) of total credit exposure and a `+68.6%` relative fraud-rate increase from Month 2 to Month 7. It highlights the core triage result: isolating the `17.42%` `High Risk (>=5 signals)` queue captures `63.62%` of all fraud incidents and `83.44%` of fraud credit exposure.

### Slide 03 — Business Context & Problem Statement

![Slide 03 — Business Context & Problem Statement](screenshots/Slide%2003.webp)

This slide frames the operational tension of account opening fraud: although fraud represents just `1.10%` of application volume, fraudsters systematically request larger credit limits while shifting tactics across months. Without multi-attribute profiling, static screening rules either overload manual reviewers or miss late-period risk escalation.

### Slide 04 — Business Objectives & Analytical Questions

![Slide 04 — Business Objectives & Analytical Questions](screenshots/Slide%2004.webp)

Four aligned analytical objectives are structured into a clear roadmap: measuring baseline fraud rate and credit exposure, mapping highest-risk categorical and financial segments, diagnosing temporal drift from Month 0 to Month 7, and operationalizing composite risk segmentation inside a single-page Power BI dashboard. Each objective directly supports operational review prioritization.

### Slide 05 — Dataset Overview & Scope

![Slide 05 — Dataset Overview & Scope](screenshots/Slide%2005.webp)

The dataset architecture visual summarizes the full 6-CSV NeurIPS 2022 BAF suite (`6.0M` total rows), centered on `Base.csv` (`1,000,000 x 32` columns across Months `0`–`7`) and benchmarked against `Variant I`–`Variant V`. It explicitly documents key scope constraints, including anonymized category codes (`BA`–`BG`, `CA`–`CG`, `AA`–`AE`) and non-calendar month indices.

### Slide 06 — Data Quality & Preparation

![Slide 06 — Data Quality & Preparation](screenshots/Slide%2006.webp)

This audit slide documents data hygiene checks showing zero physical nulls and zero duplicate rows, alongside critical semantic fixes for `-1` sentinels in `prev_address_months_count` (`71.29%`) and `bank_months_count` (`25.36%`), `44` negative `velocity_6h` noise records, and zero-variance `device_fraud_count`. All `1,000,000` applications and `11,029` fraud labels remain 100% intact after preparation.

### Slide 07 — Analytical Methodology & Approach

![Slide 07 — Analytical Methodology & Approach](screenshots/Slide%2007.webp)

A five-phase analytical pipeline links Business Understanding through Data Preparation, Star Schema Modeling & DAX (`Fact_Applications`, `Dim_Month`, `Variant_Benchmark` with 11 validated measures), Statistical Validation (`Mann-Whitney U`, `Cohen's d`, `Chi-Square`, `Cramér's V`), and Power BI Presentation. Separating `Variant_Benchmark` from `Fact_Applications` prevents row duplication across synthetic populations.

### Slide 08 — Overall Performance Overview

![Slide 08 — Overall Performance Overview](screenshots/Slide%2008.webp)

Baseline performance cards contrast fraud and non-fraud behavior across the full portfolio: `1,000,000` applications totaling `515.85M` in proposed credit limits contain `11,029` frauds (`1.1029%`) carrying `9.20M` in fraud exposure (`1.7831%`). Fraudulent applications request an average credit limit of `833.99` (`+62.8%` above the `512.30` non-fraud average) and carry a higher mean credit risk score (`177.59` vs `130.47`).

### Slide 09 — Key Findings I: Risk Segmentation & Critical Intersection

![Slide 09 — Key Findings I: Risk Segmentation & Critical Intersection](screenshots/Slide%2009.webp)

This visual highlights extreme risk concentration across categorical drivers and composite tiers: `housing_status = BA` exhibits a `3.7466%` fraud rate (`57.64%` of total fraud) and `device_os = windows` reaches `2.4694%` (`59.00%` of total fraud). Where both attributes intersect (`BA + windows`, just `5.79%` of applications), fraud rate surges to `6.7636%` (`6.13x` lift, `35.52%` of all frauds), while `High Risk (>=5 signals)` achieves a `25.9x` separation over `Low Risk` (`4.0288%` vs `0.1554%`).

### Slide 10 — Key Findings II: Credit Scores, Limit Tiers & Digital Signals

![Slide 10 — Key Findings II: Credit Scores, Limit Tiers & Digital Signals](screenshots/Slide%2010.webp)

Stratifying credit and digital attributes shows that applicants in `credit_risk_tier > 250` experience a `4.2701%` fraud rate (`3.87x` lift) and `Expansion (>1200)` credit limit requests (`15.23%` of volume) drive `70.92%` (`6.52M`) of all fraud credit exposure. Complementary digital red flags—`name_email_similarity <= 0.25` (`45.45%` of fraud), `keep_alive_session = 0` (`1.72%` vs `0.65%`), absence of other cards (`1.30%` vs `0.42%`), and `foreign_request = 1` (`2.20%` rate)—consistently reinforce fraud risk separation.

### Slide 11 — Key Findings III: Temporal Escalation & Cross-Variant Benchmark

![Slide 11 — Key Findings III: Temporal Escalation & Cross-Variant Benchmark](screenshots/Slide%2011.webp)

The dual-line temporal chart contrasts monthly fraud rate dynamics between `Base.csv` and `Variant III`–`V`: as `Base.csv` application volume declined from `150,936` in Month 3 to `96,843` in Month 7, monthly fraud counts stayed elevated above `1,400`, lifting the fraud rate from `0.8746%` (Month 2) to `1.4746%` (Month 7). Simultaneously, `housing_status = BA` share climbed to `19.81%` and mean credit risk rose to `142`–`148`, whereas `Variant III`–`V` peaked earlier at `1.57%` in Months 3–4.

### Slide 12 — Business Insights & Implications

![Slide 12 — Business Insights & Implications](screenshots/Slide%2012.webp)

Operational interpretation emphasizes two guardrails: observed lifts and effect sizes represent descriptive associations requiring experimental validation rather than causal proof, and uniform review wastes effort on the `32.11%` `Low Risk` segment (`4.52%` of fraud). Conversely, failing to gate high-limit expansion requests with composite signals leaves the largest credit exposure tier unprotected.

### Slide 13 — Business Recommendations & Action Plan

![Slide 13 — Business Recommendations & Action Plan](screenshots/Slide%2013.webp)

Recommendations are sequenced into three priority tiers: **P1** deploys tiered manual review for `High Risk (>=5 signals)` alongside strict controls on `Expansion (>1200)` limits; **P2** adds step-up OTP/KYC checks for low name-email similarity and disabled `keep_alive_session` alongside monthly Power BI drift monitoring; and **P3** audits data quality and internal categorical code dictionaries.

### Slide 14 — Conclusion & Next Steps

![Slide 14 — Conclusion & Next Steps](screenshots/Slide%2014.webp)

The closing synthesis traces the operational impact chain—routing `17.42%` of application volume (`High Risk`) captures `63.62%` of fraud cases and `83.44%` of fraud credit exposure—while outlining three immediate execution steps: validating internal code dictionaries (`BA`–`BG`, `CA`–`CG`, `AA`–`AE`), A/B testing step-up KYC rules, and recalibrating monthly thresholds.

### Slide 15 — Appendix: Supporting Information

![Slide 15 — Appendix: Supporting Information](screenshots/Slide%2015.webp)

The appendix documents core statistical effect sizes (`risk_signal_count` $d = 1.34$, `credit_risk_score` $d = 0.68$, `proposed_credit_limit` $d = 0.66$, `housing_status` $V = 0.115$), exact KPI formulas (`Fraud Rate`, `Fraud Exposure %`, `Risk Lift`), and the complete artifact inventory spanning workflow reports 01–10 and `Bank_Account_Fraud_Analysis.pbip`.

## Key Findings & Insights

- **Composite Risk Isolation (`High Risk >= 5 Signals`)**: Concentrates `63.62%` of all fraud cases (`7,017 / 11,029`) and `83.44%` of fraud credit exposure (`7,674,570 / 9,198,040`) within just `17.42%` of applications (`4.0288%` fraud rate, `3.65x` baseline lift).
- **Critical `BA + windows` Intersection**: Only `5.79%` of applications (`57,928`), yet accounts for `35.52%` of all fraud (`3,918` cases) at a `6.7636%` fraud rate (`6.13x` lift).
- **Credit Exposure Asymmetry**: Fraudulent applications request `62.79%` higher credit limits (`833.99` vs `512.30`), and `Expansion (>1200)` requests (`15.23%` of volume) drive `70.92%` of fraud credit exposure (`6,523,000`).
- **Late-Period Temporal Drift**: `Base.csv` fraud rate increased `+68.6%` relatively from Month 2 (`0.8746%`) to Month 7 (`1.4746%`) as volume fell `-35.8%` from Month 3 (`150,936`) to Month 7 (`96,843`) while `BA` share rose to `19.81%`–`20.51%`.
- **Digital & Identity Red Flags**: Low `name_email_similarity <= 0.25` captures `45.45%` of frauds (`1.8079%` rate), `keep_alive_session = 0` exhibits `1.7163%` vs `0.6531%`, `has_other_cards = 0` accounts for `91.56%` of frauds (`1.2996%` vs `0.4175%`), and `foreign_request = 1` carries `2.1987%` risk (`1.99x` lift).

| Finding | Evidence / Metric | Interpretation |
| :--- | :--- | :--- |
| Composite 8-Signal Separation | `4.0288%` (`High Risk`) vs `0.1554%` (`Low Risk`), `d = +1.3368` | Combining weak-to-moderate individual signals yields `25.9x` risk separation |
| `BA + windows` Concentration | `6.7636%` fraud rate, `35.52%` fraud share from `5.79%` volume | Housing status `BA` and `windows` OS form the strongest two-way risk cluster |
| Expansion Limit Pareto | `>1200` limit tier = `70.92%` of fraud credit exposure (`6.52M`) | High requested credit limits amplify financial exposure far beyond case count |
| Credit Score & Age Gradient | Score `>250` = `4.2701%` (`3.87x`); Age `>=60` = `3.4693%` (`3.15x`) | Fraudulent profiles skew toward mature synthetic identities and elevated risk scores |
| Cross-Variant Drift Divergence | `Base` peaks Month 7 (`1.4746%`); `Variant III`–`V` peak Month 3–4 (`1.5684%`) | Static thresholds calibrated on early months degrade under temporal or shift regimes |

## Reporting & Business Recommendations

Empirical profiling confirms that shifting from uniform screening to signal-weighted triage and adaptive monthly monitoring can protect over four-fifths of at-risk credit exposure while keeping manual review focused on fewer than one-fifth of incoming applications. Because all observed relationships are descriptive associations in anonymized data, operational rollouts should pair rule changes with controlled A/B validation and internal code mapping.

1. **Prioritize Tiered Manual Review via `risk_segment` (P1 — High)**: Route `High Risk (>=5 signals)` applications (`17.42%` of queue) to enhanced KYC and manual review, targeting `63.62%` of fraud incidents and `83.44%` of fraud credit exposure while fast-tracking `Low Risk (0-2 signals)` (`32.11%` volume, `0.1554%` rate).
2. **Gate Expansion Credit Limits (`>1200`) with Multi-Signal Checks (P1 — High)**: Require secondary verification or initial limit caps whenever `proposed_credit_limit > 1200` co-occurs with `housing_status = BA`, `device_os = windows`, or `credit_risk_score > 180` to contain the `70.92%` exposure concentration.
3. **Deploy Step-Up Digital Identity Authentication (P2 — Medium)**: Trigger OTP or document verification when `name_email_similarity <= 0.25`, `keep_alive_session = 0`, `email_is_free = 1`, or `foreign_request = 1` appear together during `INTERNET` onboarding.
4. **Institutionalize Monthly Drift Monitoring & Threshold Recalibration (P2 — Medium)**: Track monthly `Fraud Rate`, `BA` applicant share, and mean `credit_risk_score` in the Power BI dashboard to detect early- or late-period spikes similar to `Base` (Month 6–7) and `Variant III`–`V` (Month 3–4).
5. **Audit Anonymized Code Dictionaries & Zero-Variance Telemetry (P3 — Low)**: Map internal business meanings for `BA`–`BG`, `CA`–`CG`, and `AA`–`AE` with underwriting teams and audit upstream logging for `device_fraud_count` (`100%` zero) and `-1` address/bank history sentinels.

## Analysis Presentation

An executive 15-slide presentation summarizes the business context, data quality audit, statistical methodology, segment drivers, temporal drift findings, Power BI dashboard architecture, and prioritized recommendations for risk and onboarding stakeholders.

- **Presentation Structure**: Covers Title & Executive Summary (Slides 1–2), Business Context & Dataset Scope (Slides 3–5), Data Preparation & Statistical Approach (Slides 6–7), Overall KPIs & Key Findings I–III (Slides 8–11), and Implications, Recommendations, Next Steps & Appendix (Slides 12–15).
- **PowerPoint Deliverable**: [Bank Account Fraud Risk Profiling and Temporal Pattern Analysis.pptx](presentation/Bank%20Account%20Fraud%20Risk%20Profiling%20and%20Temporal%20Pattern%20Analysis.pptx)
- **PDF Deliverable**: Not present in `presentation/` in this repository (only the `.pptx` deck and 15 WebP slide exports in `screenshots/` are currently included).

## Reproducibility & Execution

Follow the steps below to reproduce the Python profiling, cleaning, transformation, and statistical validation pipeline (when local NeurIPS 2022 BAF CSV files are placed in `dataset/`) and open the interactive Power BI project.

1. **Prepare Local Environment & Raw Datasets**: Ensure Python 3 (`pandas`, `numpy`, `scipy`, `matplotlib`) and Microsoft Power BI Desktop are installed, and place `Base.csv` plus `Variant I.csv`–`Variant V.csv` inside `dataset/`.
2. **Run Data Profiling**:
   ```powershell
   python scripts/01_profile_datasets.py
   ```
3. **Run Cleaning & Star Schema Transformation**:
   ```powershell
   python scripts/02_clean_and_transform.py
   ```
4. **Run Statistical Analysis & EDA Chart Generation**:
   ```powershell
   python scripts/03_eda_and_analysis.py
   python scripts/05_generate_eda_charts.py
   ```
5. **Open & Refresh Power BI Project**: Open [Bank_Account_Fraud_Analysis.pbip](dashboard/Bank_Account_Fraud_Analysis.pbip) in Power BI Desktop, update the local CSV file path in Power Query M ([power_query_m_scripts.m](scripts/power_query_m_scripts.m)) if running from a different directory, and click **Refresh** to load `Fact_Applications`, `Dim_Month`, and `Variant_Benchmark`.

## Contributing

Contributions to extend the statistical validation, refine risk-scoring thresholds, or enhance Power BI visuals are welcome through standard pull request workflows:

1. Fork the repository.
2. Create a branch for the change.
3. Make the changes.
4. Validate or test the changes when applicable.
5. Commit and push the branch.
6. Open a pull request with a clear explanation.

## License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.

## Author & Contact

**Yohanes Dimas Pratama**

- GitHub: [github.com/weztcy](https://github.com/weztcy)
- Portfolio: [yohanesdimas.com](https://yohanesdimas.com)
- LinkedIn: [linkedin.com/in/yohanes-dimas](https://www.linkedin.com/in/yohanes-dimas)
