// ============================================================================
// Power Query M Scripts - Bank Account Fraud Risk Profiling and Temporal Pattern Analysis
// ============================================================================

// Query 1: Fact_Applications (dari Base.csv -> dengan pembersihan & transformasi setara base_transformed.csv)
let
    Source = Csv.Document(
        File.Contents("D:\Business_Intelligence_Datasets\03. Power BI\10_bank-account-fraud-dataset-neurips-2022\dataset\base_transformed.csv"),
        [Delimiter=",", Columns=60, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    SelectedColumns = Table.SelectColumns(PromotedHeaders, {
        "application_id", "month", "fraud_bool", "fraud_status",
        "income", "income_tier", "customer_age", "age_group",
        "credit_risk_score", "credit_risk_tier",
        "proposed_credit_limit", "credit_limit_tier",
        "name_email_similarity", "name_email_sim_tier",
        "housing_status", "device_os", "employment_status", "payment_type", "source",
        "velocity_6h", "velocity_6h_tier",
        "session_length_in_minutes", "session_length_tier",
        "email_type_label", "foreign_request_label", "keep_alive_label",
        "has_other_cards_label", "phone_home_label", "prev_address_label", "bank_history_label",
        "risk_signal_count", "risk_segment"
    }),
    ChangedTypes = Table.TransformColumnTypes(SelectedColumns, {
        {"application_id", Int64.Type},
        {"month", Int64.Type},
        {"fraud_bool", Int64.Type},
        {"fraud_status", type text},
        {"income", type number},
        {"income_tier", type text},
        {"customer_age", Int64.Type},
        {"age_group", type text},
        {"credit_risk_score", Int64.Type},
        {"credit_risk_tier", type text},
        {"proposed_credit_limit", type number},
        {"credit_limit_tier", type text},
        {"name_email_similarity", type number},
        {"name_email_sim_tier", type text},
        {"housing_status", type text},
        {"device_os", type text},
        {"employment_status", type text},
        {"payment_type", type text},
        {"source", type text},
        {"velocity_6h", type number},
        {"velocity_6h_tier", type text},
        {"session_length_in_minutes", type number},
        {"session_length_tier", type text},
        {"email_type_label", type text},
        {"foreign_request_label", type text},
        {"keep_alive_label", type text},
        {"has_other_cards_label", type text},
        {"phone_home_label", type text},
        {"prev_address_label", type text},
        {"bank_history_label", type text},
        {"risk_signal_count", Int64.Type},
        {"risk_segment", type text}
    }, "en-US")
in
    ChangedTypes

// Query 2: Dim_Month
let
    Source = Csv.Document(
        File.Contents("D:\Business_Intelligence_Datasets\03. Power BI\10_bank-account-fraud-dataset-neurips-2022\dataset\dim_month.csv"),
        [Delimiter=",", Columns=8, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"month", Int64.Type},
        {"month_label", type text},
        {"month_period", type text},
        {"total_applications", Int64.Type},
        {"total_frauds", Int64.Type},
        {"total_credit_exposure", type number},
        {"fraud_credit_exposure", type number},
        {"fraud_rate_pct", type number}
    }, "en-US")
in
    ChangedTypes

// Query 3: Variant_Benchmark
let
    Source = Csv.Document(
        File.Contents("D:\Business_Intelligence_Datasets\03. Power BI\10_bank-account-fraud-dataset-neurips-2022\dataset\variant_monthly_benchmark.csv"),
        [Delimiter=",", Columns=8, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"month", Int64.Type},
        {"applications", Int64.Type},
        {"frauds", Int64.Type},
        {"avg_credit_risk", type number},
        {"total_proposed_limit", type number},
        {"dataset_variant", type text},
        {"month_label", type text},
        {"fraud_rate_pct", type number}
    }, "en-US")
in
    ChangedTypes
