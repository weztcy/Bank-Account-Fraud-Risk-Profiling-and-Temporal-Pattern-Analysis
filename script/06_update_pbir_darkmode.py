import json
from pathlib import Path

REPORT_DIR = Path("reports/Bank_Account_Fraud_Analysis.Report")
LEGACY_REPORT = REPORT_DIR / "report.json"
VISUALS_DIR = REPORT_DIR / "definition/pages/ReportSectionMain/visuals"


def lit(val: str) -> dict:
    return {"expr": {"Literal": {"Value": val}}}


def solid(hex_color: str) -> dict:
    return {"solid": {"color": lit(f"'{hex_color}'")}}


def make_vco(title_text, title_color="#F8FAFC", title_size="10.5D", title_align="left", bg_color="#111827", border_color="#1F2937"):
    vco = {
        "background": [
            {"properties": {"show": lit("true"), "color": solid(bg_color), "transparency": lit("0D")}}
        ],
        "border": [
            {"properties": {"show": lit("true"), "color": solid(border_color), "radius": lit("8D")}}
        ],
    }
    if title_text is not None:
        vco["title"] = [
            {
                "properties": {
                    "show": lit("true"),
                    "text": lit(f"'{title_text}'"),
                    "fontColor": solid(title_color),
                    "fontSize": lit(title_size),
                    "fontFamily": lit("'Segoe UI Semibold'"),
                    "alignment": lit(f"'{title_align}'"),
                }
            }
        ]
    else:
        vco["title"] = [{"properties": {"show": lit("false")}}]
    return vco


def patch_visuals():
    if LEGACY_REPORT.exists():
        LEGACY_REPORT.unlink()
        print("Removed conflicting PBIR-Legacy file:", LEGACY_REPORT)

    card_meta = {
        "712277dfd66e4d669": ("Total Aplikasi", "#F8FAFC"),
        "80de4f0679e045ffb": ("Total Kasus Fraud", "#F43F5E"),
        "13d61168dec241f48": ("Fraud Rate (%)", "#F59E0B"),
        "bbdb8d784f3e4a7e9": ("Eksposur Kredit Fraud", "#38BDF8"),
        "eba5527e0ddd4d578": ("Rata-rata Limit Fraud", "#A855F7"),
    }
    slicer_meta = {
        "f19bf0df72ee4390a": "Filter Bulan",
        "575230ec7584406e8": "Segmen Risiko",
        "fe1768d59bde44b8b": "Device OS",
    }
    chart_meta = {
        "91b470bece89486f8": ("Tren Volume Aplikasi & Fraud Rate per Bulan (M0–M7)", (16, 194, 540, 268)),
        "d8a319f73dc8445eb": ("Fraud Rate (%) menurut Status Hunian", (568, 194, 504, 268)),
        "ece4e8e715f544a7b": ("Fraud Rate (%) menurut Device OS", (1084, 194, 500, 268)),
        "ba1204c2edfb4b19b": ("Fraud Rate (%) menurut Tier Skor Risiko Kredit", (16, 472, 462, 250)),
        "91c70ff93b7345bfa": ("Fraud Rate (%) menurut Tier Limit Kredit", (490, 472, 462, 250)),
    }

    for vpath in sorted(VISUALS_DIR.glob("*/visual.json")):
        data = json.loads(vpath.read_text(encoding="utf-8"))
        vid = data["name"]
        vis = data["visual"]
        vtype = vis["visualType"]

        if vid in card_meta:
            title, accent = card_meta[vid]
            data["position"]["y"] = 94
            data["position"]["height"] = 90
            vis["visualContainerObjects"] = make_vco(title, title_color="#94A3B8", title_size="9.5D", title_align="center")
            vis["objects"]["categoryLabels"] = [{"properties": {"show": lit("false")}}]
            vis["objects"]["labels"][0]["properties"]["color"] = solid(accent)

        elif vid in slicer_meta:
            title = slicer_meta[vid]
            data["position"]["y"] = 10
            data["position"]["height"] = 74
            vis["visualContainerObjects"] = make_vco(title, title_color="#94A3B8", title_size="9D", title_align="left")
            vis["objects"]["header"] = [{"properties": {"show": lit("false")}}]
            vis["objects"]["items"] = [
                {
                    "properties": {
                        "fontColor": solid("#F8FAFC"),
                        "background": solid("#1E293B"),
                        "textSize": lit("9D"),
                    }
                }
            ]

        elif vid in chart_meta:
            title, (x, y, w, h) = chart_meta[vid]
            data["position"].update({"x": x, "y": y, "width": w, "height": h})
            vis["visualContainerObjects"] = make_vco(title, title_color="#F8FAFC", title_size="10.5D", title_align="left")
            objs = vis.setdefault("objects", {})
            objs["labels"] = [{"properties": {"show": lit("true"), "color": solid("#F8FAFC"), "fontSize": lit("8.5D")}}]
            objs["categoryAxis"] = [{"properties": {"showAxisTitle": lit("false"), "labelColor": solid("#CBD5E1"), "fontSize": lit("8.5D")}}]
            if vtype == "lineClusteredColumnComboChart":
                objs["legend"] = [{"properties": {"show": lit("true"), "position": lit("'Top'"), "labelColor": solid("#CBD5E1"), "fontSize": lit("8.5D")}}]
                objs["valueAxis"] = [{"properties": {"showAxisTitle": lit("false"), "labelColor": solid("#94A3B8"), "secLabelColor": solid("#FDA4AF"), "gridlineColor": solid("#1E293B"), "fontSize": lit("8D")}}]
            else:
                objs["valueAxis"] = [{"properties": {"showAxisTitle": lit("false"), "labelColor": solid("#94A3B8"), "gridlineColor": solid("#1E293B"), "fontSize": lit("8D")}}]

        elif vid == "362e80242f4e40e69":  # tableEx
            data["position"].update({"x": 964, "y": 472, "width": 620, "height": 250})
            vis["visualContainerObjects"] = make_vco("Ringkasan Segmentasi Risiko Komposit (risk_segment)", title_color="#F8FAFC", title_size="10.5D")
            col_renames = {
                "Fact_Applications.risk_segment": "Segmen Risiko",
                "Fact_Applications.Total Applications": "Aplikasi",
                "Fact_Applications.Total Fraud Cases": "Fraud",
                "Fact_Applications.Fraud Rate": "Fraud Rate",
                "Fact_Applications.Risk Lift": "Lift",
                "Fact_Applications.Fraud Credit Exposure": "Eksposur Fraud",
            }
            for proj in vis["query"]["queryState"]["Values"]["projections"]:
                qref = proj["queryRef"]
                if qref in col_renames:
                    proj["displayName"] = col_renames[qref]
            vis["objects"]["columnHeaders"] = [
                {
                    "properties": {
                        "fontColor": solid("#38BDF8"),
                        "backColor": solid("#0F172A"),
                        "fontSize": lit("8.5D"),
                        "wordWrap": lit("true"),
                    }
                }
            ]
            vis["objects"]["values"] = [
                {
                    "properties": {
                        "fontColorPrimary": solid("#F1F5F9"),
                        "backColorPrimary": solid("#111827"),
                        "fontColorSecondary": solid("#E2E8F0"),
                        "backColorSecondary": solid("#1E293B"),
                        "fontSize": lit("8.5D"),
                    }
                }
            ]
            vis["objects"]["total"] = [
                {
                    "properties": {
                        "totals": lit("true"),
                        "fontColor": solid("#F8FAFC"),
                        "backColor": solid("#0F172A"),
                        "fontSize": lit("8.5D"),
                    }
                }
            ]
            vis["objects"]["grid"] = [
                {
                    "properties": {
                        "gridVertical": lit("false"),
                        "gridHorizontal": lit("true"),
                        "gridHorizontalColor": solid("#1E293B"),
                        "outlineColor": solid("#334155"),
                    }
                }
            ]

        elif vid == "661c1b3264e944f5b":  # Header textbox
            data["position"].update({"x": 16, "y": 10, "width": 860, "height": 74})

        elif vid in ("b60d12d858ef47c8b", "92c3564ea67d434cb"):  # Bottom insight & rec textboxes
            data["position"].update({"y": 732, "height": 156})
            paras = vis["objects"]["general"][0]["properties"]["paragraphs"]
            for idx, p in enumerate(paras):
                for tr in p.get("textRuns", []):
                    ts = tr.setdefault("textStyle", {})
                    ts["fontSize"] = "10.5pt" if idx == 0 else "8.5pt"

        vpath.write_text(json.dumps(data, indent=2), encoding="utf-8")
        print(f"Patched PBIR visual: {vid} ({vtype})")


if __name__ == "__main__":
    patch_visuals()
