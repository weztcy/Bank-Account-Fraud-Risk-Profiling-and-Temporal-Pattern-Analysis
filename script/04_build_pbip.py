import json
import uuid
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR / "reports"
DATASET_DIR = BASE_DIR / "dataset"

PROJECT_NAME = "Bank_Account_Fraud_Analysis"
PBIP_FILE = REPORTS_DIR / f"{PROJECT_NAME}.pbip"
SM_DIR = REPORTS_DIR / f"{PROJECT_NAME}.SemanticModel"
RPT_DIR = REPORTS_DIR / f"{PROJECT_NAME}.Report"


def guid() -> str:
    return str(uuid.uuid4())


def build_semantic_model():
    SM_DIR.mkdir(parents=True, exist_ok=True)
    (SM_DIR / "definition.pbism").write_text(
        json.dumps({"version": "1.0", "settings": {}}, indent=2),
        encoding="utf-8",
    )

    fact_path_m = str((DATASET_DIR / "base_transformed.csv").resolve())
    month_path_m = str((DATASET_DIR / "dim_month.csv").resolve())
    bench_path_m = str((DATASET_DIR / "variant_monthly_benchmark.csv").resolve())

    fact_m = [
        "let",
        f'    Source = Csv.Document(File.Contents("{fact_path_m}"), [Delimiter=",", Columns=60, Encoding=65001, QuoteStyle=QuoteStyle.None]),',
        '    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),',
        '    SelectedColumns = Table.SelectColumns(PromotedHeaders, {"application_id", "month", "fraud_bool", "fraud_status", "income", "income_tier", "customer_age", "age_group", "credit_risk_score", "credit_risk_tier", "proposed_credit_limit", "credit_limit_tier", "name_email_similarity", "name_email_sim_tier", "housing_status", "device_os", "employment_status", "payment_type", "source", "velocity_6h", "velocity_6h_tier", "session_length_in_minutes", "session_length_tier", "email_type_label", "foreign_request_label", "keep_alive_label", "has_other_cards_label", "phone_home_label", "prev_address_label", "bank_history_label", "risk_signal_count", "risk_segment"}),',
        '    ChangedTypes = Table.TransformColumnTypes(SelectedColumns, {{"application_id", Int64.Type}, {"month", Int64.Type}, {"fraud_bool", Int64.Type}, {"fraud_status", type text}, {"income", type number}, {"income_tier", type text}, {"customer_age", Int64.Type}, {"age_group", type text}, {"credit_risk_score", Int64.Type}, {"credit_risk_tier", type text}, {"proposed_credit_limit", type number}, {"credit_limit_tier", type text}, {"name_email_similarity", type number}, {"name_email_sim_tier", type text}, {"housing_status", type text}, {"device_os", type text}, {"employment_status", type text}, {"payment_type", type text}, {"source", type text}, {"velocity_6h", type number}, {"velocity_6h_tier", type text}, {"session_length_in_minutes", type number}, {"session_length_tier", type text}, {"email_type_label", type text}, {"foreign_request_label", type text}, {"keep_alive_label", type text}, {"has_other_cards_label", type text}, {"phone_home_label", type text}, {"prev_address_label", type text}, {"bank_history_label", type text}, {"risk_signal_count", Int64.Type}, {"risk_segment", type text}}, "en-US")',
        "in",
        "    ChangedTypes",
    ]

    month_m = [
        "let",
        f'    Source = Csv.Document(File.Contents("{month_path_m}"), [Delimiter=",", Columns=8, Encoding=65001, QuoteStyle=QuoteStyle.None]),',
        '    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),',
        '    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {{"month", Int64.Type}, {"month_label", type text}, {"month_period", type text}, {"total_applications", Int64.Type}, {"total_frauds", Int64.Type}, {"total_credit_exposure", type number}, {"fraud_credit_exposure", type number}, {"fraud_rate_pct", type number}}, "en-US")',
        "in",
        "    ChangedTypes",
    ]

    bench_m = [
        "let",
        f'    Source = Csv.Document(File.Contents("{bench_path_m}"), [Delimiter=",", Columns=8, Encoding=65001, QuoteStyle=QuoteStyle.None]),',
        '    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),',
        '    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {{"month", Int64.Type}, {"applications", Int64.Type}, {"frauds", Int64.Type}, {"avg_credit_risk", type number}, {"total_proposed_limit", type number}, {"dataset_variant", type text}, {"month_label", type text}, {"fraud_rate_pct", type number}}, "en-US")',
        "in",
        "    ChangedTypes",
    ]

    def col_def(name, dtype, summarize="none"):
        return {
            "name": name,
            "dataType": dtype,
            "sourceColumn": name,
            "summarizeBy": summarize,
        }

    fact_cols = [
        col_def("application_id", "int64"),
        col_def("month", "int64"),
        col_def("fraud_bool", "int64", "sum"),
        col_def("fraud_status", "string"),
        col_def("income", "double"),
        col_def("income_tier", "string"),
        col_def("customer_age", "int64"),
        col_def("age_group", "string"),
        col_def("credit_risk_score", "int64"),
        col_def("credit_risk_tier", "string"),
        col_def("proposed_credit_limit", "double", "sum"),
        col_def("credit_limit_tier", "string"),
        col_def("name_email_similarity", "double"),
        col_def("name_email_sim_tier", "string"),
        col_def("housing_status", "string"),
        col_def("device_os", "string"),
        col_def("employment_status", "string"),
        col_def("payment_type", "string"),
        col_def("source", "string"),
        col_def("velocity_6h", "double"),
        col_def("velocity_6h_tier", "string"),
        col_def("session_length_in_minutes", "double"),
        col_def("session_length_tier", "string"),
        col_def("email_type_label", "string"),
        col_def("foreign_request_label", "string"),
        col_def("keep_alive_label", "string"),
        col_def("has_other_cards_label", "string"),
        col_def("phone_home_label", "string"),
        col_def("prev_address_label", "string"),
        col_def("bank_history_label", "string"),
        col_def("risk_signal_count", "int64"),
        col_def("risk_segment", "string"),
    ]

    measures = [
        {"name": "Total Applications", "expression": "COUNTROWS ( Fact_Applications )", "formatString": "#,##0"},
        {"name": "Total Fraud Cases", "expression": "SUM ( Fact_Applications[fraud_bool] )", "formatString": "#,##0"},
        {"name": "Fraud Rate", "expression": "DIVIDE ( [Total Fraud Cases], [Total Applications], 0 )", "formatString": "0.00%"},
        {"name": "Baseline Fraud Rate", "expression": "CALCULATE ( [Fraud Rate], ALL ( Fact_Applications ), ALL ( Dim_Month ) )", "formatString": "0.00%"},
        {"name": "Risk Lift", "expression": "DIVIDE ( [Fraud Rate], [Baseline Fraud Rate], 0 )", "formatString": "0.00\"x\""},
        {"name": "Fraud Share", "expression": "DIVIDE ( [Total Fraud Cases], CALCULATE ( [Total Fraud Cases], ALL ( Fact_Applications ), ALL ( Dim_Month ) ), 0 )", "formatString": "0.0%"},
        {"name": "Total Credit Exposure", "expression": "SUM ( Fact_Applications[proposed_credit_limit] )", "formatString": "#,##0"},
        {"name": "Fraud Credit Exposure", "expression": "CALCULATE ( SUM ( Fact_Applications[proposed_credit_limit] ), Fact_Applications[fraud_bool] = 1 )", "formatString": "#,##0"},
        {"name": "Fraud Exposure Share", "expression": "DIVIDE ( [Fraud Credit Exposure], [Total Credit Exposure], 0 )", "formatString": "0.00%"},
        {"name": "Avg Credit Limit Fraud", "expression": "CALCULATE ( AVERAGE ( Fact_Applications[proposed_credit_limit] ), Fact_Applications[fraud_bool] = 1 )", "formatString": "#,##0"},
        {"name": "Avg Credit Risk Fraud", "expression": "CALCULATE ( AVERAGE ( Fact_Applications[credit_risk_score] ), Fact_Applications[fraud_bool] = 1 )", "formatString": "#,##0.0"},
    ]

    model_bim = {
        "compatibilityLevel": 1567,
        "model": {
            "culture": "en-US",
            "defaultPowerBIDataSourceVersion": "powerBI_V3",
            "tables": [
                {
                    "name": "Fact_Applications",
                    "columns": fact_cols,
                    "measures": measures,
                    "partitions": [{"name": "Fact_Applications", "mode": "import", "source": {"type": "m", "expression": fact_m}}],
                },
                {
                    "name": "Dim_Month",
                    "columns": [
                        col_def("month", "int64"),
                        {"name": "month_label", "dataType": "string", "sourceColumn": "month_label", "sortByColumn": "month", "summarizeBy": "none"},
                        col_def("month_period", "string"),
                        col_def("total_applications", "int64"),
                        col_def("total_frauds", "int64"),
                        col_def("total_credit_exposure", "double"),
                        col_def("fraud_credit_exposure", "double"),
                        col_def("fraud_rate_pct", "double"),
                    ],
                    "partitions": [{"name": "Dim_Month", "mode": "import", "source": {"type": "m", "expression": month_m}}],
                },
                {
                    "name": "Variant_Benchmark",
                    "columns": [
                        col_def("month", "int64"),
                        col_def("applications", "int64"),
                        col_def("frauds", "int64"),
                        col_def("avg_credit_risk", "double"),
                        col_def("total_proposed_limit", "double"),
                        col_def("dataset_variant", "string"),
                        col_def("month_label", "string"),
                        col_def("fraud_rate_pct", "double"),
                    ],
                    "partitions": [{"name": "Variant_Benchmark", "mode": "import", "source": {"type": "m", "expression": bench_m}}],
                },
            ],
            "relationships": [
                {"name": guid(), "fromTable": "Fact_Applications", "fromColumn": "month", "toTable": "Dim_Month", "toColumn": "month"},
                {"name": guid(), "fromTable": "Variant_Benchmark", "fromColumn": "month", "toTable": "Dim_Month", "toColumn": "month"},
            ],
        },
    }

    (SM_DIR / "model.bim").write_text(json.dumps(model_bim, indent=2), encoding="utf-8")


def apply_dark_vc_objects(single_visual: dict, title_text, title_color="#F8FAFC", title_size="10.5D", title_align="left", bg_color="#111827", border_color="#1F2937"):
    vc = single_visual.setdefault("vcObjects", {})
    if title_text is not None:
        vc["title"] = [
            {
                "properties": {
                    "show": {"expr": {"Literal": {"Value": "true"}}},
                    "text": {"expr": {"Literal": {"Value": f"'{title_text}'"}}},
                    "fontColor": {"solid": {"color": {"expr": {"Literal": {"Value": f"'{title_color}'"}}}}},
                    "fontSize": {"expr": {"Literal": {"Value": title_size}}},
                    "fontFamily": {"expr": {"Literal": {"Value": "'Segoe UI Semibold'"}}},
                    "alignment": {"expr": {"Literal": {"Value": f"'{title_align}'"}}},
                }
            }
        ]
    else:
        vc["title"] = [{"properties": {"show": {"expr": {"Literal": {"Value": "false"}}}}}]

    vc["background"] = [
        {
            "properties": {
                "show": {"expr": {"Literal": {"Value": "true"}}},
                "color": {"solid": {"color": {"expr": {"Literal": {"Value": f"'{bg_color}'"}}}}},
                "transparency": {"expr": {"Literal": {"Value": "0D"}}},
            }
        }
    ]
    vc["border"] = [
        {
            "properties": {
                "show": {"expr": {"Literal": {"Value": "true"}}},
                "color": {"solid": {"color": {"expr": {"Literal": {"Value": f"'{border_color}'"}}}}},
                "radius": {"expr": {"Literal": {"Value": "8D"}}},
            }
        }
    ]


def make_vc(x, y, w, h, z, title_text, config_obj, title_color="#F8FAFC", title_size="10.5D", title_align="left", bg_color="#111827", border_color="#1F2937"):
    config_obj["name"] = guid()[:20].replace("-", "")
    apply_dark_vc_objects(
        config_obj["singleVisual"],
        title_text=title_text,
        title_color=title_color,
        title_size=title_size,
        title_align=title_align,
        bg_color=bg_color,
        border_color=border_color,
    )
    return {
        "x": float(x),
        "y": float(y),
        "z": int(z),
        "width": float(w),
        "height": float(h),
        "config": json.dumps(config_obj),
        "filters": "[]",
        "tabOrder": int(z),
    }


def make_textbox(x, y, w, h, z, paragraphs, bg_color="#111827", border_color="#1F2937"):
    cfg = {
        "layouts": [{"id": 0, "position": {"x": float(x), "y": float(y), "z": int(z), "width": float(w), "height": float(h), "tabOrder": int(z)}}],
        "singleVisual": {
            "visualType": "textbox",
            "drillFilterOtherVisuals": True,
            "objects": {"general": [{"properties": {"paragraphs": paragraphs}}]},
        },
    }
    return make_vc(x, y, w, h, z, None, cfg, bg_color=bg_color, border_color=border_color)


def make_kpi_card(x, y, w, h, z, measure_name, title_id, accent_color="#38BDF8"):
    cfg = {
        "layouts": [{"id": 0, "position": {"x": float(x), "y": float(y), "z": int(z), "width": float(w), "height": float(h), "tabOrder": int(z)}}],
        "singleVisual": {
            "visualType": "card",
            "projections": {"Values": [{"queryRef": f"Fact_Applications.{measure_name}"}]},
            "prototypeQuery": {
                "Version": 2,
                "From": [{"Name": "f", "Entity": "Fact_Applications", "Type": 0}],
                "Select": [
                    {
                        "Measure": {"Expression": {"SourceRef": {"Source": "f"}}, "Property": measure_name},
                        "Name": f"Fact_Applications.{measure_name}",
                    }
                ],
            },
            "drillFilterOtherVisuals": True,
            "objects": {
                "labels": [
                    {
                        "properties": {
                            "color": {"solid": {"color": {"expr": {"Literal": {"Value": f"'{accent_color}'"}}}}},
                            "fontSize": {"expr": {"Literal": {"Value": "24D"}}},
                            "fontFamily": {"expr": {"Literal": {"Value": "'Segoe UI Bold'"}}},
                            "labelDisplayUnits": {"expr": {"Literal": {"Value": "1D"}}},
                        }
                    }
                ],
                "categoryLabels": [{"properties": {"show": {"expr": {"Literal": {"Value": "false"}}}}}],
            },
        },
    }
    return make_vc(x, y, w, h, z, title_id, cfg, title_color="#94A3B8", title_size="9.5D", title_align="center")


def make_slicer(x, y, w, h, z, table, col, title_text):
    cfg = {
        "layouts": [{"id": 0, "position": {"x": float(x), "y": float(y), "z": int(z), "width": float(w), "height": float(h), "tabOrder": int(z)}}],
        "singleVisual": {
            "visualType": "slicer",
            "projections": {"Values": [{"queryRef": f"{table}.{col}", "active": True}]},
            "prototypeQuery": {
                "Version": 2,
                "From": [{"Name": "t", "Entity": table, "Type": 0}],
                "Select": [
                    {
                        "Column": {"Expression": {"SourceRef": {"Source": "t"}}, "Property": col},
                        "Name": f"{table}.{col}",
                    }
                ],
            },
            "drillFilterOtherVisuals": True,
            "objects": {
                "data": [{"properties": {"mode": {"expr": {"Literal": {"Value": "'Dropdown'"}}}}}],
                "header": [
                    {
                        "properties": {
                            "show": {"expr": {"Literal": {"Value": "true"}}},
                            "fontColor": {"solid": {"color": {"expr": {"Literal": {"Value": "'#94A3B8'"}}}}},
                            "background": {"solid": {"color": {"expr": {"Literal": {"Value": "'#111827'"}}}}},
                            "textSize": {"expr": {"Literal": {"Value": "9D"}}},
                            "outline": {"expr": {"Literal": {"Value": "'None'"}}},
                        }
                    }
                ],
                "items": [
                    {
                        "properties": {
                            "fontColor": {"solid": {"color": {"expr": {"Literal": {"Value": "'#F8FAFC'"}}}}},
                            "background": {"solid": {"color": {"expr": {"Literal": {"Value": "'#1E293B'"}}}}},
                            "textSize": {"expr": {"Literal": {"Value": "9D"}}},
                        }
                    }
                ],
            },
        },
    }
    return make_vc(x, y, w, h, z, None, cfg, bg_color="#111827", border_color="#1F2937")


def make_bar_or_col_chart(x, y, w, h, z, visual_type, cat_table, cat_col, val_measure, title_text, bar_color="#38BDF8", sort_desc=True):
    order_dir = 2 if sort_desc else 1
    sort_target = (
        {"Measure": {"Expression": {"SourceRef": {"Source": "f"}}, "Property": val_measure}}
        if sort_desc
        else {"Column": {"Expression": {"SourceRef": {"Source": "c"}}, "Property": cat_col}}
    )
    from_list = [{"Name": "f", "Entity": "Fact_Applications", "Type": 0}]
    if cat_table != "Fact_Applications":
        from_list.append({"Name": "c", "Entity": cat_table, "Type": 0})
        cat_src = "c"
    else:
        cat_src = "f"
        if not sort_desc:
            sort_target = {"Column": {"Expression": {"SourceRef": {"Source": "f"}}, "Property": cat_col}}

    cfg = {
        "layouts": [{"id": 0, "position": {"x": float(x), "y": float(y), "z": int(z), "width": float(w), "height": float(h), "tabOrder": int(z)}}],
        "singleVisual": {
            "visualType": visual_type,
            "projections": {
                "Category": [{"queryRef": f"{cat_table}.{cat_col}", "active": True}],
                "Y": [{"queryRef": f"Fact_Applications.{val_measure}"}],
            },
            "prototypeQuery": {
                "Version": 2,
                "From": from_list,
                "Select": [
                    {"Column": {"Expression": {"SourceRef": {"Source": cat_src}}, "Property": cat_col}, "Name": f"{cat_table}.{cat_col}"},
                    {"Measure": {"Expression": {"SourceRef": {"Source": "f"}}, "Property": val_measure}, "Name": f"Fact_Applications.{val_measure}"},
                ],
                "OrderBy": [{"Direction": order_dir, "Expression": sort_target}],
            },
            "drillFilterOtherVisuals": True,
            "objects": {
                "dataPoint": [{"properties": {"fill": {"solid": {"color": {"expr": {"Literal": {"Value": f"'{bar_color}'"}}}}}}}],
                "labels": [
                    {
                        "properties": {
                            "show": {"expr": {"Literal": {"Value": "true"}}},
                            "color": {"solid": {"color": {"expr": {"Literal": {"Value": "'#F8FAFC'"}}}}},
                            "fontSize": {"expr": {"Literal": {"Value": "8.5D"}}},
                        }
                    }
                ],
                "categoryAxis": [
                    {
                        "properties": {
                            "showAxisTitle": {"expr": {"Literal": {"Value": "false"}}},
                            "labelColor": {"solid": {"color": {"expr": {"Literal": {"Value": "'#CBD5E1'"}}}}},
                            "fontSize": {"expr": {"Literal": {"Value": "8.5D"}}},
                        }
                    }
                ],
                "valueAxis": [
                    {
                        "properties": {
                            "showAxisTitle": {"expr": {"Literal": {"Value": "false"}}},
                            "labelColor": {"solid": {"color": {"expr": {"Literal": {"Value": "'#94A3B8'"}}}}},
                            "gridlineColor": {"solid": {"color": {"expr": {"Literal": {"Value": "'#1E293B'"}}}}},
                            "fontSize": {"expr": {"Literal": {"Value": "8D"}}},
                        }
                    }
                ],
            },
        },
    }
    return make_vc(x, y, w, h, z, title_text, cfg)


def make_combo_trend(x, y, w, h, z):
    cfg = {
        "layouts": [{"id": 0, "position": {"x": float(x), "y": float(y), "z": int(z), "width": float(w), "height": float(h), "tabOrder": int(z)}}],
        "singleVisual": {
            "visualType": "lineClusteredColumnComboChart",
            "projections": {
                "Category": [{"queryRef": "Dim_Month.month_label", "active": True}],
                "Y": [{"queryRef": "Fact_Applications.Total Applications"}],
                "Y2": [{"queryRef": "Fact_Applications.Fraud Rate"}],
            },
            "prototypeQuery": {
                "Version": 2,
                "From": [
                    {"Name": "d", "Entity": "Dim_Month", "Type": 0},
                    {"Name": "f", "Entity": "Fact_Applications", "Type": 0},
                ],
                "Select": [
                    {"Column": {"Expression": {"SourceRef": {"Source": "d"}}, "Property": "month_label"}, "Name": "Dim_Month.month_label"},
                    {"Measure": {"Expression": {"SourceRef": {"Source": "f"}}, "Property": "Total Applications"}, "Name": "Fact_Applications.Total Applications"},
                    {"Measure": {"Expression": {"SourceRef": {"Source": "f"}}, "Property": "Fraud Rate"}, "Name": "Fact_Applications.Fraud Rate"},
                ],
                "OrderBy": [{"Direction": 1, "Expression": {"Column": {"Expression": {"SourceRef": {"Source": "d"}}, "Property": "month"}}}],
            },
            "drillFilterOtherVisuals": True,
            "objects": {
                "dataPoint": [
                    {"properties": {"fill": {"solid": {"color": {"expr": {"Literal": {"Value": "'#2563EB'"}}}}}}, "selector": {"metadata": "Fact_Applications.Total Applications"}},
                    {"properties": {"fill": {"solid": {"color": {"expr": {"Literal": {"Value": "'#F43F5E'"}}}}}}, "selector": {"metadata": "Fact_Applications.Fraud Rate"}},
                ],
                "labels": [
                    {
                        "properties": {
                            "show": {"expr": {"Literal": {"Value": "true"}}},
                            "color": {"solid": {"color": {"expr": {"Literal": {"Value": "'#F8FAFC'"}}}}},
                            "fontSize": {"expr": {"Literal": {"Value": "8D"}}},
                        }
                    }
                ],
                "legend": [
                    {
                        "properties": {
                            "show": {"expr": {"Literal": {"Value": "true"}}},
                            "position": {"expr": {"Literal": {"Value": "'Top'"}}},
                            "labelColor": {"solid": {"color": {"expr": {"Literal": {"Value": "'#CBD5E1'"}}}}},
                            "fontSize": {"expr": {"Literal": {"Value": "8.5D"}}},
                        }
                    }
                ],
                "categoryAxis": [
                    {
                        "properties": {
                            "showAxisTitle": {"expr": {"Literal": {"Value": "false"}}},
                            "labelColor": {"solid": {"color": {"expr": {"Literal": {"Value": "'#CBD5E1'"}}}}},
                            "fontSize": {"expr": {"Literal": {"Value": "8.5D"}}},
                        }
                    }
                ],
                "valueAxis": [
                    {
                        "properties": {
                            "showAxisTitle": {"expr": {"Literal": {"Value": "false"}}},
                            "labelColor": {"solid": {"color": {"expr": {"Literal": {"Value": "'#94A3B8'"}}}}},
                            "secLabelColor": {"solid": {"color": {"expr": {"Literal": {"Value": "'#FDA4AF'"}}}}},
                            "gridlineColor": {"solid": {"color": {"expr": {"Literal": {"Value": "'#1E293B'"}}}}},
                            "fontSize": {"expr": {"Literal": {"Value": "8D"}}},
                        }
                    }
                ],
            },
        },
    }
    return make_vc(x, y, w, h, z, "Tren Volume Aplikasi & Fraud Rate per Bulan (M0–M7)", cfg)


def make_risk_table(x, y, w, h, z):
    cfg = {
        "layouts": [{"id": 0, "position": {"x": float(x), "y": float(y), "z": int(z), "width": float(w), "height": float(h), "tabOrder": int(z)}}],
        "singleVisual": {
            "visualType": "tableEx",
            "projections": {
                "Values": [
                    {"queryRef": "Fact_Applications.risk_segment"},
                    {"queryRef": "Fact_Applications.Total Applications"},
                    {"queryRef": "Fact_Applications.Total Fraud Cases"},
                    {"queryRef": "Fact_Applications.Fraud Rate"},
                    {"queryRef": "Fact_Applications.Risk Lift"},
                    {"queryRef": "Fact_Applications.Fraud Credit Exposure"},
                ]
            },
            "prototypeQuery": {
                "Version": 2,
                "From": [{"Name": "f", "Entity": "Fact_Applications", "Type": 0}],
                "Select": [
                    {"Column": {"Expression": {"SourceRef": {"Source": "f"}}, "Property": "risk_segment"}, "Name": "Fact_Applications.risk_segment"},
                    {"Measure": {"Expression": {"SourceRef": {"Source": "f"}}, "Property": "Total Applications"}, "Name": "Fact_Applications.Total Applications"},
                    {"Measure": {"Expression": {"SourceRef": {"Source": "f"}}, "Property": "Total Fraud Cases"}, "Name": "Fact_Applications.Total Fraud Cases"},
                    {"Measure": {"Expression": {"SourceRef": {"Source": "f"}}, "Property": "Fraud Rate"}, "Name": "Fact_Applications.Fraud Rate"},
                    {"Measure": {"Expression": {"SourceRef": {"Source": "f"}}, "Property": "Risk Lift"}, "Name": "Fact_Applications.Risk Lift"},
                    {"Measure": {"Expression": {"SourceRef": {"Source": "f"}}, "Property": "Fraud Credit Exposure"}, "Name": "Fact_Applications.Fraud Credit Exposure"},
                ],
                "OrderBy": [{"Direction": 2, "Expression": {"Measure": {"Expression": {"SourceRef": {"Source": "f"}}, "Property": "Fraud Rate"}}}],
            },
            "columnProperties": {
                "Fact_Applications.risk_segment": {"displayName": "Segmen Risiko"},
                "Fact_Applications.Total Applications": {"displayName": "Aplikasi"},
                "Fact_Applications.Total Fraud Cases": {"displayName": "Fraud"},
                "Fact_Applications.Fraud Rate": {"displayName": "Fraud Rate"},
                "Fact_Applications.Risk Lift": {"displayName": "Lift"},
                "Fact_Applications.Fraud Credit Exposure": {"displayName": "Eksposur Fraud"},
            },
            "drillFilterOtherVisuals": True,
            "objects": {
                "columnHeaders": [
                    {
                        "properties": {
                            "fontColor": {"solid": {"color": {"expr": {"Literal": {"Value": "'#38BDF8'"}}}}},
                            "backColor": {"solid": {"color": {"expr": {"Literal": {"Value": "'#0F172A'"}}}}},
                            "fontSize": {"expr": {"Literal": {"Value": "8.5D"}}},
                            "wordWrap": {"expr": {"Literal": {"Value": "true"}}},
                        }
                    }
                ],
                "values": [
                    {
                        "properties": {
                            "fontColorPrimary": {"solid": {"color": {"expr": {"Literal": {"Value": "'#F1F5F9'"}}}}},
                            "backColorPrimary": {"solid": {"color": {"expr": {"Literal": {"Value": "'#111827'"}}}}},
                            "fontColorSecondary": {"solid": {"color": {"expr": {"Literal": {"Value": "'#E2E8F0'"}}}}},
                            "backColorSecondary": {"solid": {"color": {"expr": {"Literal": {"Value": "'#1E293B'"}}}}},
                            "fontSize": {"expr": {"Literal": {"Value": "8.5D"}}},
                        }
                    }
                ],
                "total": [
                    {
                        "properties": {
                            "totals": {"expr": {"Literal": {"Value": "true"}}},
                            "fontColor": {"solid": {"color": {"expr": {"Literal": {"Value": "'#F8FAFC'"}}}}},
                            "backColor": {"solid": {"color": {"expr": {"Literal": {"Value": "'#0F172A'"}}}}},
                            "fontSize": {"expr": {"Literal": {"Value": "8.5D"}}},
                        }
                    }
                ],
                "grid": [
                    {
                        "properties": {
                            "gridVertical": {"expr": {"Literal": {"Value": "false"}}},
                            "gridHorizontal": {"expr": {"Literal": {"Value": "true"}}},
                            "gridHorizontalColor": {"solid": {"color": {"expr": {"Literal": {"Value": "'#1E293B'"}}}}},
                            "outlineColor": {"solid": {"color": {"expr": {"Literal": {"Value": "'#334155'"}}}}},
                        }
                    }
                ],
            },
        },
    }
    return make_vc(x, y, w, h, z, "Ringkasan Segmentasi Risiko Komposit (risk_segment)", cfg)


def build_report():
    res_dir = RPT_DIR / "StaticResources" / "RegisteredResources"
    res_dir.mkdir(parents=True, exist_ok=True)

    (RPT_DIR / "definition.pbir").write_text(
        json.dumps(
            {
                "version": "4.0",
                "datasetReference": {
                    "byPath": {"path": f"../{PROJECT_NAME}.SemanticModel"},
                    "byConnection": None,
                },
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    dark_theme = {
        "name": "DarkRiskTheme",
        "dataColors": ["#2563EB", "#F43F5E", "#F59E0B", "#10B981", "#A855F7", "#38BDF8"],
        "background": "#0B1120",
        "foreground": "#F8FAFC",
        "foregroundNeutralSecondary": "#CBD5E1",
        "backgroundLight": "#111827",
        "backgroundNeutral": "#1E293B",
        "tableAccent": "#38BDF8",
        "textClasses": {
            "callout": {"color": "#F8FAFC", "fontFace": "Segoe UI Bold"},
            "title": {"color": "#F8FAFC", "fontFace": "Segoe UI Semibold"},
            "header": {"color": "#F8FAFC", "fontFace": "Segoe UI Semibold"},
            "label": {"color": "#CBD5E1", "fontFace": "Segoe UI"},
        },
        "visualStyles": {
            "*": {
                "*": {
                    "background": [{"show": True, "color": {"solid": {"color": "#111827"}}, "transparency": 0}],
                    "border": [{"show": True, "color": {"solid": {"color": "#1F2937"}}, "radius": 8}],
                    "title": [{"fontColor": {"solid": {"color": "#F8FAFC"}}, "fontSize": 10.5, "fontFamily": "Segoe UI Semibold"}],
                    "categoryAxis": [{"labelColor": {"solid": {"color": "#CBD5E1"}}}],
                    "valueAxis": [{"labelColor": {"solid": {"color": "#94A3B8"}}, "gridlineColor": {"solid": {"color": "#1E293B"}}}],
                    "labels": [{"color": {"solid": {"color": "#F8FAFC"}}}],
                }
            },
            "page": {
                "*": {
                    "background": [{"color": {"solid": {"color": "#0B1120"}}, "transparency": 0}],
                    "outspace": [{"color": {"solid": {"color": "#0B1120"}}, "transparency": 0}],
                }
            },
        },
    }
    (res_dir / "DarkRiskTheme.json").write_text(json.dumps(dark_theme, indent=2), encoding="utf-8")

    header_paragraphs = [
        {
            "textRuns": [
                {
                    "value": "Bank Account Fraud Risk Profiling and Temporal Pattern Analysis",
                    "textStyle": {"fontWeight": "bold", "fontSize": "17pt", "color": "#F8FAFC", "fontFamily": "Segoe UI"},
                }
            ]
        },
        {
            "textRuns": [
                {
                    "value": "Dashboard Analisis Risiko & Pola Temporal Pengajuan Rekening Bank | Sumber: Base.csv (1.000.000 Aplikasi, Bulan 0–7)",
                    "textStyle": {"fontSize": "9.5pt", "color": "#94A3B8", "fontFamily": "Segoe UI"},
                }
            ]
        },
    ]

    insights_paragraphs = [
        {
            "textRuns": [
                {"value": "Insight Utama & Temuan Kunci", "textStyle": {"fontWeight": "bold", "fontSize": "10.5pt", "color": "#38BDF8", "fontFamily": "Segoe UI"}}
            ]
        },
        {
            "textRuns": [
                {"value": "• Konsentrasi Risiko Tinggi: Segmen High Risk (>=5 Sinyal) hanya 17,4% aplikasi namun menyumbang 63,6% kasus fraud (4,03% rate, Lift 3,65x) & 83,4% eksposur fraud.", "textStyle": {"fontSize": "8.5pt", "color": "#E2E8F0", "fontFamily": "Segoe UI"}}
            ]
        },
        {
            "textRuns": [
                {"value": "• Pendorong Dominan & Irisan Kritis: Housing 'BA' (3,75%) dan Device OS 'windows' (2,47%) bertemu pada irisan BA+Windows (5,8% volume) yang menampung 35,5% fraud (6,76% rate).", "textStyle": {"fontSize": "8.5pt", "color": "#E2E8F0", "fontFamily": "Segoe UI"}}
            ]
        },
        {
            "textRuns": [
                {"value": "• Eskalasi Temporal: Fraud rate melonjak +68,6% relatif dari 0,87% (Bulan 2) ke 1,47% (Bulan 7) seiring kenaikan pangsa BA dan skor risiko kredit meski volume turun.", "textStyle": {"fontSize": "8.5pt", "color": "#E2E8F0", "fontFamily": "Segoe UI"}}
            ]
        },
    ]

    recs_paragraphs = [
        {
            "textRuns": [
                {"value": "Rekomendasi Bisnis & Catatan Data", "textStyle": {"fontWeight": "bold", "fontSize": "10.5pt", "color": "#10B981", "fontFamily": "Segoe UI"}}
            ]
        },
        {
            "textRuns": [
                {"value": "• Prioritas Skrining: Terapkan manual review berlapis pada segmen High Risk (>=5 Sinyal), terutama pengajuan limit Ekspansi (>1200) yang menguasai 70,9% eksposur fraud.", "textStyle": {"fontSize": "8.5pt", "color": "#E2E8F0", "fontFamily": "Segoe UI"}}
            ]
        },
        {
            "textRuns": [
                {"value": "• Adaptive Rule Tuning: Kalibrasi ulang ambang tiap periode karena benchmark Variant III–V menunjukkan lonjakan fraud dapat bergeser ke Bulan 3–4 (1,57%).", "textStyle": {"fontSize": "8.5pt", "color": "#E2E8F0", "fontFamily": "Segoe UI"}}
            ]
        },
        {
            "textRuns": [
                {"value": "• Catatan & Batasan: Kode BA–BG/CA–CG/AA–AE bersifat anonim; bulan berbentuk indeks 0–7; seluruh temuan merupakan asosiasi deskriptif, bukan hubungan kausal.", "textStyle": {"fontSize": "8.5pt", "color": "#94A3B8", "fontFamily": "Segoe UI"}}
            ]
        },
    ]

    visuals = [
        # Row 1: Header & 3 Dark Slicers (y: 12..84)
        make_textbox(16, 12, 860, 72, 1, header_paragraphs, bg_color="#0F172A", border_color="#1E293B"),
        make_slicer(888, 12, 224, 72, 2, "Dim_Month", "month_label", "Filter Bulan"),
        make_slicer(1124, 12, 232, 72, 3, "Fact_Applications", "risk_segment", "Segmen Risiko"),
        make_slicer(1368, 12, 216, 72, 4, "Fact_Applications", "device_os", "Device OS"),

        # Row 2: 5 KPI Cards (y: 94..184)
        make_kpi_card(16, 94, 304, 90, 5, "Total Applications", "Total Aplikasi", "#F8FAFC"),
        make_kpi_card(332, 94, 304, 90, 6, "Total Fraud Cases", "Total Kasus Fraud", "#F43F5E"),
        make_kpi_card(648, 94, 304, 90, 7, "Fraud Rate", "Fraud Rate (%)", "#F59E0B"),
        make_kpi_card(964, 94, 304, 90, 8, "Fraud Credit Exposure", "Eksposur Kredit Fraud", "#38BDF8"),
        make_kpi_card(1280, 94, 304, 90, 9, "Avg Credit Limit Fraud", "Rata-rata Limit Fraud", "#A855F7"),

        # Row 3: Trend + Housing + Device OS (y: 194..462)
        make_combo_trend(16, 194, 540, 268, 10),
        make_bar_or_col_chart(568, 194, 504, 268, 11, "barChart", "Fact_Applications", "housing_status", "Fraud Rate", "Fraud Rate (%) menurut Status Hunian", "#F43F5E", True),
        make_bar_or_col_chart(1084, 194, 500, 268, 12, "barChart", "Fact_Applications", "device_os", "Fraud Rate", "Fraud Rate (%) menurut Device OS", "#38BDF8", True),

        # Row 4: Credit Risk Tier + Credit Limit Tier + Risk Segment Table (y: 472..722)
        make_bar_or_col_chart(16, 472, 462, 250, 13, "columnChart", "Fact_Applications", "credit_risk_tier", "Fraud Rate", "Fraud Rate (%) menurut Tier Skor Risiko Kredit", "#F59E0B", True),
        make_bar_or_col_chart(490, 472, 462, 250, 14, "columnChart", "Fact_Applications", "credit_limit_tier", "Fraud Rate", "Fraud Rate (%) menurut Tier Limit Kredit", "#A855F7", True),
        make_risk_table(964, 472, 620, 250, 15),

        # Row 5: Insights & Recommendations Footer (y: 732..888 -> h: 156, plenty of breathing room)
        make_textbox(16, 732, 778, 156, 16, insights_paragraphs, bg_color="#0F172A", border_color="#1E293B"),
        make_textbox(806, 732, 778, 156, 17, recs_paragraphs, bg_color="#0F172A", border_color="#1E293B"),
    ]

    report_json = {
        "config": json.dumps(
            {
                "version": "5.59",
                "themeCollection": {
                    "baseTheme": {"name": "CY24SU10", "version": "5.59", "type": 2},
                    "customTheme": {"name": "DarkRiskTheme", "version": "5.59", "type": 1},
                },
                "activeSectionIndex": 0,
                "defaultDrillFilterOtherVisuals": True,
                "settings": {"useNewFilterPaneExperience": True, "allowChangeFilterTypes": True},
            }
        ),
        "layoutOptimization": 0,
        "resourcePackages": [
            {
                "resourcePackage": {
                    "disabled": False,
                    "items": [{"name": "DarkRiskTheme", "path": "DarkRiskTheme.json", "type": 100}],
                    "name": "RegisteredResources",
                    "type": 1,
                }
            }
        ],
        "sections": [
            {
                "config": json.dumps(
                    {
                        "objects": {
                            "background": [
                                {
                                    "properties": {
                                        "color": {"solid": {"color": {"expr": {"Literal": {"Value": "'#0B1120'"}}}}},
                                        "transparency": {"expr": {"Literal": {"Value": "0D"}}},
                                    }
                                }
                            ]
                        }
                    }
                ),
                "displayName": "Bank Account Fraud Dashboard",
                "displayOption": 1,
                "filters": "[]",
                "height": 900.0,
                "name": "ReportSectionMain",
                "ordinal": 0,
                "visualContainers": visuals,
                "width": 1600.0,
            }
        ],
    }

    (RPT_DIR / "report.json").write_text(json.dumps(report_json, indent=2), encoding="utf-8")


def main():
    PBIP_FILE.write_text(
        json.dumps(
            {
                "version": "1.0",
                "artifacts": [{"report": {"path": f"{PROJECT_NAME}.Report"}}],
                "settings": {"enableAutoRecovery": True},
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    build_semantic_model()
    build_report()
    print(f"PBIP project updated with full dark-mode styling: {PBIP_FILE}")


if __name__ == "__main__":
    main()
