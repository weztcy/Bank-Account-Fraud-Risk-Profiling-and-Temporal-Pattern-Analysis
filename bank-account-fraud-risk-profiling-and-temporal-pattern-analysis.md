# Portfolio Project Data — Bank Account Fraud Risk Profiling and Temporal Pattern Analysis

- **Category:** `data-analysis` (`Data Analytics`)
- **Accent Color:** `emerald`
- **Target Assets Folder:** `public/images/projects/bank_account_fraud_risk/`
- **Required Local Images:** `banner.webp`, `slide01.webp` .. `slide15.webp`

## TypeScript Data (`ProjectCaseStudy`)

```typescript
{
  "id": "bank-account-fraud-risk-profiling-and-temporal-pattern-analysis",
  "code": "PRO-81 // DA-12",
  "title": "Bank Account Fraud Risk Profiling and Temporal Pattern Analysis",
  "category": "data-analysis",
  "categoryLabel": "Data Analytics",
  "year": "2026",
  "status": "Completed",
  "accentColor": "emerald",
  "repoUrl": "https://github.com/weztcy/Bank-Account-Fraud-Risk-Profiling-and-Temporal-Pattern-Analysis",
  "license": "MIT License",
  "banner": "/images/projects/bank_account_fraud_risk/banner.webp",
  "summary": "Profiles bank account fraud across 1M applications using Python and Power BI, isolating 63.6% of fraud and 83.4% of exposure in 17.4% of volume.",
  "projectDescription": "Hybrid Python and Power BI fraud analytics across 1,000,000 NeurIPS 2022 BAF applications (Months 0-7) and five shift variants. Combines sentinel remediation, Mann-Whitney and Chi-Square testing, 8-signal risk segmentation, and Star Schema DAX dashboarding.",
  "architectureSummary": "Python Profiling & Sentinel Cleaning -> Star Schema CSVs -> Power Query M & DAX -> Dark-Mode Power BI PBIP Dashboard",
  "techStack": [
    "Python",
    "Pandas",
    "NumPy",
    "SciPy",
    "Matplotlib",
    "Power BI",
    "Power Query",
    "DAX",
    "Canva"
  ],
  "telemetryMatrix": {
    "projectType": "Hybrid BI & Fraud Risk Analytics",
    "targetPlatform": "Power BI Desktop & Python",
    "primaryDomain": "Banking Fraud & Risk Profiling",
    "architecturePipeline": "Python ETL to Power BI Star Schema",
    "testingAndAudit": "Verified",
    "projectStatus": "Completed",
    "projectYear": "2026"
  },
  "dataAnalyticsProjectInfo": {
    "projectType": "Hybrid Risk Profiling & BI Dashboard",
    "developmentStatus": "Completed",
    "analysisYear": "2026",
    "dataDomain": "Digital Banking & Fraud Risk",
    "projectCategory": "Data Analytics"
  },
  "dataAnalyticsBusinessContext": "Digital bank account onboarding accelerates customer acquisition while expanding exposure to synthetic identities and inflated credit limit requests. With confirmed fraud at 1.1029% across 1,000,000 applications and rising 68.6% from Month 2 to Month 7, risk teams require multi-signal profiling to prioritize manual review.",
  "dataAnalyticsAnalyticalObjectives": [
    {
      "title": "Baseline Fraud & Credit Exposure Quantification",
      "description": "Measure overall and monthly fraud incidence alongside total proposed credit limit exposure across the 1,000,000-application primary population.",
      "targetMetric": "Fraud Rate & Fraud Credit Exposure"
    },
    {
      "title": "High-Risk Segment & Driver Isolation",
      "description": "Identify categorical, financial, and device telemetry dimensions driving disproportionate fraud rates and risk lift.",
      "targetMetric": "Risk Lift & Fraud Share (%)"
    },
    {
      "title": "Temporal Drift & Cross-Variant Benchmarking",
      "description": "Evaluate monthly shifts in fraud rate and applicant risk composition across Months 0-7 against Variant I through Variant V.",
      "targetMetric": "Monthly Fraud Rate Trend (%)"
    },
    {
      "title": "Composite Risk Triage Operationalization",
      "description": "Engineer an empirical 8-signal composite risk segment and deliver an interactive single-page dark-mode Power BI dashboard.",
      "targetMetric": "High-Risk Capture Rate (%)"
    }
  ],
  "dataAnalyticsDatasetOverview": {
    "dataSource": "NeurIPS 2022 Bank Account Fraud (BAF) Tabular Dataset Suite (Base.csv & Variant I-V)",
    "dataPeriod": "Relative Month Index 0 to 7 (8 Observation Months)",
    "recordsCount": "1,000,000 Primary Records (6,000,000 Suite Total)",
    "variablesCount": "32 Raw Columns (60 Transformed Fact Columns)",
    "description": "Application-level digital bank account opening records containing demographic, credit risk score, requested credit limit, velocity, identity similarity, and device telemetry attributes with binary fraud_bool target labels."
  },
  "dataAnalyticsDataPreparation": [
    {
      "step": "01",
      "title": "Sentinel -1 Remediation & Missingness Flags",
      "description": "Converted implicit -1 sentinel codes across five duration/count fields (including 71.29% in prev_address_months_count and 25.36% in bank_months_count) to NaN while preserving binary sentinel flags.",
      "badge": "Data Hygiene"
    },
    {
      "step": "02",
      "title": "Synthetic Noise & Zero-Variance Handling",
      "description": "Set 44 negative velocity_6h noise rows to NaN with audit flags, isolated positive intended_balcon_amount values, and removed zero-variance device_fraud_count from the analytical fact table.",
      "badge": "Validity Audit"
    },
    {
      "step": "03",
      "title": "Deterministic Key & String Normalization",
      "description": "Inserted deterministic application_id (1 to 1,000,000), trimmed categorical string fields, and preserved all statistical credit-limit and risk-score extremes without row deletion.",
      "badge": "Integrity Check"
    },
    {
      "step": "04",
      "title": "Risk Tier Binning & Composite Signal Engineering",
      "description": "Engineered seven ordinal risk tiers plus an 8-signal composite risk_signal_count and risk_segment, alongside dim_month.csv and variant_monthly_benchmark.csv Star Schema tables.",
      "badge": "Feature Engineering"
    }
  ],
  "analyticalMethodology": {
    "summary": "The workflow pairs Python non-parametric statistics (Mann-Whitney U, Cohen's d, Chi-Square, and Cramér's V) with a Power BI Star Schema semantic model and reconciled DAX measures. Effect sizes and risk lift isolate structural risk concentration while tracking temporal drift across six dataset variants.",
    "methods": [
      {
        "name": "Composite Risk Signal Scoring",
        "description": "Aggregates eight empirical high-risk binary indicators into risk_signal_count (0-8) to stratify applications into Low Risk (0-2), Medium Risk (3-4), and High Risk (>=5) queues.",
        "badge": "Risk Triage"
      },
      {
        "name": "Non-Parametric Difference & Effect Size Testing",
        "description": "Applies two-sided Mann-Whitney U tests and Cohen's d across 26 numeric features to quantify true distributional separation between fraud and non-fraud applications.",
        "badge": "Hypothesis Test"
      },
      {
        "name": "Categorical Association & Cross-Tabulation",
        "description": "Evaluates Chi-Square independence and Cramér's V across 14 categorical features and multi-dimensional housing-by-device intersections.",
        "badge": "Association Analysis"
      },
      {
        "name": "Cross-Variant Temporal Drift Analysis",
        "description": "Tracks monthly fraud rate, application volume, BA housing share, and credit risk score shifts from Month 0 to Month 7 across Base and Variants I-V.",
        "badge": "Temporal Profiling"
      }
    ]
  },
  "analysisWorkflow": {
    "summary": "End-to-end 10-stage analytical pipeline progressing from business framing and 6M-row profiling through Star Schema transformation, statistical validation, Power BI dashboarding, and executive reporting.",
    "steps": [
      {
        "stepNumber": "01",
        "phase": "Business Understanding",
        "title": "Define Fraud Risk KPIs & Scope",
        "description": "Established fraud rate, proposed credit exposure, and risk lift KPIs alongside anonymity constraints across Base.csv and Variants I-V."
      },
      {
        "stepNumber": "02",
        "phase": "Data Inspection",
        "title": "Profile Six BAF Suite CSVs",
        "description": "Audited 6,000,000 records across Base and Variants I-V, verifying zero physical nulls, zero duplicates, and schema differences."
      },
      {
        "stepNumber": "03",
        "phase": "Data Cleaning",
        "title": "Remediate Sentinels & Synthetic Noise",
        "description": "Converted -1 sentinels and 44 negative velocity_6h entries to NaN with binary audit flags while reconciling 11,029 frauds 100%."
      },
      {
        "stepNumber": "04",
        "phase": "Data Transformation",
        "title": "Build Star Schema & Composite Tiers",
        "description": "Engineered seven risk tiers, 8-signal risk_segment, dim_month.csv, and variant_monthly_benchmark.csv for Power BI."
      },
      {
        "stepNumber": "05",
        "phase": "Statistical Analysis",
        "title": "Execute Effect-Size & Drift Validation",
        "description": "Ran Mann-Whitney U, Cohen's d, Chi-Square, Cramér's V, and monthly driver-shift diagnostics across all transformed features."
      },
      {
        "stepNumber": "06",
        "phase": "BI Modeling & Dashboarding",
        "title": "Compile Dark-Mode Power BI PBIP Report",
        "description": "Built a 17-visual single-page Power BI dashboard with 11 DAX measures cross-validated against Python via Analysis Services."
      },
      {
        "stepNumber": "07",
        "phase": "Executive Reporting",
        "title": "Deliver 15-Slide Findings & Action Plan",
        "description": "Synthesized descriptive risk associations, priority P1-P3 controls, and governance next steps into a 15-slide presentation."
      }
    ]
  },
  "dataAnalyticsPresentationSlides": [
    {
      "slideNumber": 1,
      "title": "Cover Slide — Bank Account Fraud Risk Profiling and Temporal Pattern Analysis",
      "imageUrl": "/images/projects/bank_account_fraud_risk/slide01.webp"
    },
    {
      "slideNumber": 2,
      "title": "Executive Summary",
      "imageUrl": "/images/projects/bank_account_fraud_risk/slide02.webp"
    },
    {
      "slideNumber": 3,
      "title": "Business Context & Problem Statement",
      "imageUrl": "/images/projects/bank_account_fraud_risk/slide03.webp"
    },
    {
      "slideNumber": 4,
      "title": "Business Objectives & Analytical Questions",
      "imageUrl": "/images/projects/bank_account_fraud_risk/slide04.webp"
    },
    {
      "slideNumber": 5,
      "title": "Dataset Overview & Scope",
      "imageUrl": "/images/projects/bank_account_fraud_risk/slide05.webp"
    },
    {
      "slideNumber": 6,
      "title": "Data Quality & Preparation",
      "imageUrl": "/images/projects/bank_account_fraud_risk/slide06.webp"
    },
    {
      "slideNumber": 7,
      "title": "Analytical Methodology & Approach",
      "imageUrl": "/images/projects/bank_account_fraud_risk/slide07.webp"
    },
    {
      "slideNumber": 8,
      "title": "Overall Performance Overview",
      "imageUrl": "/images/projects/bank_account_fraud_risk/slide08.webp"
    },
    {
      "slideNumber": 9,
      "title": "Key Findings I — Risk Segmentation & Critical Intersection",
      "imageUrl": "/images/projects/bank_account_fraud_risk/slide09.webp"
    },
    {
      "slideNumber": 10,
      "title": "Key Findings II — Credit Scores, Limit Tiers & Digital Signals",
      "imageUrl": "/images/projects/bank_account_fraud_risk/slide10.webp"
    },
    {
      "slideNumber": 11,
      "title": "Key Findings III — Temporal Escalation & Cross-Variant Benchmark",
      "imageUrl": "/images/projects/bank_account_fraud_risk/slide11.webp"
    },
    {
      "slideNumber": 12,
      "title": "Business Insights & Implications",
      "imageUrl": "/images/projects/bank_account_fraud_risk/slide12.webp"
    },
    {
      "slideNumber": 13,
      "title": "Business Recommendations & Action Plan",
      "imageUrl": "/images/projects/bank_account_fraud_risk/slide13.webp"
    },
    {
      "slideNumber": 14,
      "title": "Conclusion & Next Steps",
      "imageUrl": "/images/projects/bank_account_fraud_risk/slide14.webp"
    },
    {
      "slideNumber": 15,
      "title": "Appendix — Supporting Information",
      "imageUrl": "/images/projects/bank_account_fraud_risk/slide15.webp"
    }
  ],
  "dataAnalyticsKeyFindings": [
    {
      "metricValue": "63.62%",
      "metricLabel": "High-Risk Fraud Capture",
      "title": "Composite 8-Signal Segmentation Isolates Majority of Fraud",
      "description": "The High Risk (>=5 signals) segment represents just 17.42% of applications (174,170) yet captures 7,017 of 11,029 fraud cases at a 4.0288% fraud rate (25.9x Low Risk).",
      "impactTag": "Risk Triage"
    },
    {
      "metricValue": "83.44%",
      "metricLabel": "High-Risk Exposure Share",
      "title": "Disproportionate Credit Exposure Concentrated in High-Risk Tier",
      "description": "High Risk applications account for 7,674,570 out of 9,198,040 total fraud credit exposure, driven by fraudsters requesting 62.8% higher limits (833.99 vs 512.30).",
      "impactTag": "Credit Exposure"
    },
    {
      "metricValue": "6.76%",
      "metricLabel": "BA + Windows Fraud Rate",
      "title": "Critical Housing and Device OS Intersection",
      "description": "Applications combining housing_status BA and windows OS represent only 5.79% of volume (57,928) but generate 3,918 frauds (35.52% of all fraud, 6.13x lift).",
      "impactTag": "Segment Hotspot"
    },
    {
      "metricValue": "70.92%",
      "metricLabel": "Expansion Limit Exposure",
      "title": "Pareto Concentration in Expansion Credit Limits (>1200)",
      "description": "Only 15.23% of applicants request credit limits above 1,200, yet this tier drives 36.82% of fraud incidents and 6,523,000 in fraud credit exposure.",
      "impactTag": "Limit Control"
    },
    {
      "metricValue": "+68.6%",
      "metricLabel": "Relative Rate Surge",
      "title": "Late-Period Temporal Escalation Across Months 2 to 7",
      "description": "Base.csv fraud rate climbed from 0.8746% in Month 2 to 1.4746% in Month 7 as volume dropped 35.8% while BA housing share rose to 19.81% and mean credit risk reached 142-148.",
      "impactTag": "Temporal Drift"
    },
    {
      "metricValue": "4.27%",
      "metricLabel": "Score >250 Fraud Rate",
      "title": "Monotonic Risk Gradient Across Credit Score & Age Tiers",
      "description": "Applicants with credit_risk_score > 250 hit a 4.2701% fraud rate (3.87x lift), while age >= 60 reaches 3.4693% (3.15x lift) compared to 0.4793% for age <= 20.",
      "impactTag": "Risk Profiling"
    }
  ],
  "recommendationsAndConclusion": {
    "recommendations": [
      {
        "title": "Deploy Tiered Manual Review via Composite Risk Segment",
        "action": "Route High Risk (>=5 signals) applications (17.42% of volume) to enhanced KYC and manual review to intercept 63.62% of fraud and 83.44% of exposure while fast-tracking Low Risk queues.",
        "priority": "HIGH"
      },
      {
        "title": "Gate Expansion Credit Limits (>1200) with Multi-Signal Rules",
        "action": "Enforce secondary verification or initial limit caps when proposed_credit_limit > 1200 co-occurs with housing_status BA, windows OS, or credit_risk_score > 180.",
        "priority": "HIGH"
      },
      {
        "title": "Enforce Step-Up Digital Identity Authentication",
        "action": "Trigger OTP or document verification when name_email_similarity <= 0.25, keep_alive_session = 0, email_is_free = 1, or foreign_request = 1 appear on INTERNET onboarding.",
        "priority": "MEDIUM"
      },
      {
        "title": "Institutionalize Monthly Temporal Drift Calibration",
        "action": "Monitor monthly fraud rate, BA share, and mean credit risk in Power BI to recalibrate screening thresholds ahead of late-period surges or Variant III-V style early spikes.",
        "priority": "MEDIUM"
      },
      {
        "title": "Audit Internal Category Dictionaries & Telemetry Logging",
        "action": "Map anonymized codes (BA-BG, CA-CG, AA-AE) with underwriting stakeholders and investigate upstream zero-variance logging on device_fraud_count and -1 history sentinels.",
        "priority": "STRATEGIC"
      }
    ],
    "conclusion": "Combining eight empirical risk signals into a composite triage tier captures 63.62% of fraud cases and 83.44% of fraud credit exposure within 17.42% of application volume. Paired with expansion-limit controls and monthly drift monitoring in Power BI, organizations can target high-risk queues without adding review friction."
  },
  "dataAnalyticsSupportingFiles": [
    {
      "name": "Bank_Account_Fraud_Analysis.pbip",
      "format": "PBIP"
    },
    {
      "name": "dashboard_power_bi_16x9.png",
      "format": "PNG"
    },
    {
      "name": "Bank Account Fraud Risk Profiling and Temporal Pattern Analysis.pptx",
      "format": "PPTX"
    },
    {
      "name": "01_profile_datasets.py",
      "format": "PY"
    },
    {
      "name": "02_clean_and_transform.py",
      "format": "PY"
    },
    {
      "name": "03_eda_and_analysis.py",
      "format": "PY"
    },
    {
      "name": "dax_measures.dax",
      "format": "DAX"
    },
    {
      "name": "power_query_m_scripts.m",
      "format": "M"
    },
    {
      "name": "dim_month.csv",
      "format": "CSV"
    },
    {
      "name": "variant_monthly_benchmark.csv",
      "format": "CSV"
    },
    {
      "name": "analysis_results.json",
      "format": "JSON"
    },
    {
      "name": "dax_validation.json",
      "format": "JSON"
    }
  ]
}
```
