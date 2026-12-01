import json
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

VIZ_DIR = Path("visualization")
VIZ_DIR.mkdir(exist_ok=True)
ANALYSIS = json.loads(Path("scripts/analysis_results.json").read_text(encoding="utf-8"))
BENCH = pd.read_csv("dataset/variant_monthly_benchmark.csv")

BG = "#0B1120"
CARD = "#111827"
GRID = "#1E293B"
TEXT = "#F8FAFC"
MUTED = "#94A3B8"
CYAN = "#38BDF8"
ROSE = "#F43F5E"
AMBER = "#F59E0B"
EMERALD = "#10B981"
PURPLE = "#A855F7"

plt.rcParams.update({
    "figure.facecolor": BG,
    "axes.facecolor": CARD,
    "axes.edgecolor": GRID,
    "axes.labelcolor": TEXT,
    "text.color": TEXT,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "font.family": "DejaVu Sans",
})


def chart_temporal_trend():
    m_df = pd.DataFrame(ANALYSIS["temporal_monthly"])
    m_df["month"] = m_df["month"].astype(int)
    m_df = m_df.sort_values("month")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6.2), dpi=200)
    fig.patch.set_facecolor(BG)

    # Left: Base.csv Volume vs Fraud Rate
    x = np.arange(len(m_df))
    bars = ax1.bar(x, m_df["applications"] / 1000.0, color="#1E40AF", alpha=0.85, width=0.58, label="Volume Aplikasi (Ribu)")
    ax1.set_xticks(x)
    ax1.set_xticklabels([f"Bulan {m}" for m in m_df["month"]], fontsize=10)
    ax1.set_ylabel("Volume Aplikasi (Ribu)", color=CYAN, fontsize=11)
    ax1.set_ylim(0, 185)
    ax1.grid(axis="y", color=GRID, linestyle="--", alpha=0.6)
    ax1.set_title("Base.csv: Volume Aplikasi vs Fraud Rate (Bulan 0–7)", fontsize=13, fontweight="bold", pad=12)

    ax1_r = ax1.twinx()
    ax1_r.plot(x, m_df["fraud_rate_pct"], color=ROSE, marker="o", linewidth=2.8, markersize=7, label="Fraud Rate (%)")
    ax1_r.set_ylabel("Fraud Rate (%)", color=ROSE, fontsize=11)
    ax1_r.set_ylim(0, 1.85)
    ax1_r.tick_params(axis="y", colors=ROSE)
    for xi, yr in zip(x, m_df["fraud_rate_pct"]):
        ax1_r.annotate(f"{yr:.2f}%", (xi, yr), textcoords="offset points", xytext=(0, 9), ha="center", color="#FDA4AF", fontsize=9, fontweight="bold")

    # Right: Cross-variant monthly fraud rate benchmark
    colors = {
        "Base": CYAN,
        "Variant I": "#60A5FA",
        "Variant II": "#818CF8",
        "Variant III": ROSE,
        "Variant IV": AMBER,
        "Variant V": EMERALD,
    }
    for vname, grp in BENCH.groupby("dataset_variant"):
        grp = grp.sort_values("month")
        lw = 2.8 if vname == "Base" else 1.8
        ls = "-" if vname in ("Base", "Variant III", "Variant V") else "--"
        ax2.plot(grp["month"], grp["fraud_rate_pct"], marker="o", markersize=4.5, linewidth=lw, linestyle=ls, color=colors.get(vname, MUTED), label=vname)
    ax2.set_xticks(range(8))
    ax2.set_xticklabels([f"Bulan {m}" for m in range(8)], fontsize=10)
    ax2.set_ylabel("Fraud Rate (%)", fontsize=11)
    ax2.set_ylim(0.5, 1.8)
    ax2.grid(True, color=GRID, linestyle="--", alpha=0.6)
    ax2.set_title("Benchmark Lintas Varian: Pola Pergeseran Fraud Rate Bulanan", fontsize=13, fontweight="bold", pad=12)
    ax2.legend(facecolor=CARD, edgecolor=GRID, fontsize=9, ncol=2, loc="upper left")

    fig.tight_layout(pad=2.0)
    out = VIZ_DIR / "eda_temporal_trend.png"
    fig.savefig(out, dpi=200, facecolor=BG)
    plt.close(fig)
    print("Saved", out)


def chart_categorical_drivers():
    fig, axes = plt.subplots(1, 3, figsize=(18, 6.0), dpi=200)
    fig.patch.set_facecolor(BG)

    panels = [
        ("housing_status", "Fraud Rate (%) per Status Hunian", ROSE),
        ("device_os", "Fraud Rate (%) per Device OS", CYAN),
        ("employment_status", "Fraud Rate (%) per Status Pekerjaan", AMBER),
    ]
    for ax, (key, title, col) in zip(axes, panels):
        df = pd.DataFrame(ANALYSIS["segments"][key]).sort_values("fraud_rate_pct", ascending=True)
        y = np.arange(len(df))
        ax.barh(y, df["fraud_rate_pct"], color=col, alpha=0.88, height=0.6)
        ax.axvline(1.1029, color=MUTED, linestyle="--", linewidth=1.2, label="Baseline (1,10%)")
        ax.set_yticks(y)
        ax.set_yticklabels(df[key], fontsize=10)
        ax.set_xlabel("Fraud Rate (%)", fontsize=10)
        ax.set_title(title, fontsize=12, fontweight="bold", pad=10)
        ax.grid(axis="x", color=GRID, linestyle="--", alpha=0.6)
        max_x = df["fraud_rate_pct"].max()
        ax.set_xlim(0, max_x * 1.28)
        for yi, (rate, sh) in enumerate(zip(df["fraud_rate_pct"], df["fraud_share_pct"])):
            ax.text(rate + max_x * 0.02, yi, f"{rate:.2f}% ({sh:.1f}%)", va="center", fontsize=8.5, color=TEXT)
        ax.legend(facecolor=CARD, edgecolor=GRID, fontsize=8.5, loc="lower right")

    fig.tight_layout(pad=2.0)
    out = VIZ_DIR / "eda_categorical_drivers.png"
    fig.savefig(out, dpi=200, facecolor=BG)
    plt.close(fig)
    print("Saved", out)


def chart_risk_segmentation_and_credit():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6.2), dpi=200)
    fig.patch.set_facecolor(BG)

    # Left: Risk Segment share comparison (App Share vs Fraud Share vs Exposure Share)
    rs = pd.DataFrame(ANALYSIS["segments"]["risk_segment"])
    order = ["Low Risk (0-2 Sinyal)", "Medium Risk (3-4 Sinyal)", "High Risk (>=5 Sinyal)"]
    rs["risk_segment"] = pd.Categorical(rs["risk_segment"], categories=order, ordered=True)
    rs = rs.sort_values("risk_segment")
    rs["exp_share_pct"] = (rs["fraud_credit_exposure"] / rs["fraud_credit_exposure"].sum() * 100).round(2)

    x = np.arange(len(rs))
    w = 0.25
    ax1.bar(x - w, rs["app_share_pct"], width=w, color=CYAN, label="% Total Aplikasi")
    ax1.bar(x, rs["fraud_share_pct"], width=w, color=ROSE, label="% Kasus Fraud")
    ax1.bar(x + w, rs["exp_share_pct"], width=w, color=PURPLE, label="% Eksposur Fraud")
    ax1.set_xticks(x)
    ax1.set_xticklabels([f"{s}\n(Rate: {r:.2f}%)" for s, r in zip(rs["risk_segment"], rs["fraud_rate_pct"])], fontsize=9.5)
    ax1.set_ylabel("Pangsa (%)", fontsize=11)
    ax1.set_ylim(0, 95)
    ax1.grid(axis="y", color=GRID, linestyle="--", alpha=0.6)
    ax1.set_title("Efektivitas Segmentasi Risiko Komposit (risk_segment)", fontsize=13, fontweight="bold", pad=12)
    ax1.legend(facecolor=CARD, edgecolor=GRID, fontsize=9.5)
    for idx in range(len(rs)):
        ax1.text(idx - w, rs["app_share_pct"].iloc[idx] + 1.5, f"{rs['app_share_pct'].iloc[idx]:.1f}%", ha="center", fontsize=8.5, color=CYAN)
        ax1.text(idx, rs["fraud_share_pct"].iloc[idx] + 1.5, f"{rs['fraud_share_pct'].iloc[idx]:.1f}%", ha="center", fontsize=8.5, color="#FDA4AF", fontweight="bold")
        ax1.text(idx + w, rs["exp_share_pct"].iloc[idx] + 1.5, f"{rs['exp_share_pct'].iloc[idx]:.1f}%", ha="center", fontsize=8.5, color="#D8B4FE")

    # Right: Credit Risk Tier vs Fraud Rate
    cr = pd.DataFrame(ANALYSIS["segments"]["credit_risk_tier"])
    x2 = np.arange(len(cr))
    bars = ax2.bar(x2, cr["fraud_rate_pct"], color=[EMERALD, CYAN, AMBER, "#FB7185", ROSE], width=0.58)
    ax2.axhline(1.1029, color=MUTED, linestyle="--", linewidth=1.2, label="Baseline (1,10%)")
    ax2.set_xticks(x2)
    ax2.set_xticklabels(cr["credit_risk_tier"], fontsize=9, rotation=12)
    ax2.set_ylabel("Fraud Rate (%)", fontsize=11)
    ax2.set_ylim(0, 5.0)
    ax2.grid(axis="y", color=GRID, linestyle="--", alpha=0.6)
    ax2.set_title("Fraud Rate (%) menurut Tier Skor Risiko Kredit", fontsize=13, fontweight="bold", pad=12)
    ax2.legend(facecolor=CARD, edgecolor=GRID, fontsize=9.5)
    for xi, (rate, lift) in enumerate(zip(cr["fraud_rate_pct"], cr["lift_vs_baseline"])):
        ax2.text(xi, rate + 0.12, f"{rate:.2f}%\n({lift:.2f}x)", ha="center", fontsize=8.5, color=TEXT, fontweight="bold")

    fig.tight_layout(pad=2.0)
    out = VIZ_DIR / "eda_risk_segments_and_credit.png"
    fig.savefig(out, dpi=200, facecolor=BG)
    plt.close(fig)
    print("Saved", out)


def chart_housing_device_heatmap():
    ct = pd.DataFrame(ANALYSIS["cross_tab_high_risk"])
    piv = ct.pivot(index="housing_status", columns="device_os", values="fraud_rate_pct").fillna(0)
    fig, ax = plt.subplots(figsize=(10, 5.6), dpi=200)
    fig.patch.set_facecolor(BG)
    im = ax.imshow(piv.values, cmap="magma", aspect="auto")
    ax.set_xticks(np.arange(len(piv.columns)))
    ax.set_xticklabels(piv.columns, fontsize=10)
    ax.set_yticks(np.arange(len(piv.index)))
    ax.set_yticklabels(piv.index, fontsize=10)
    ax.set_title("Peta Panas Fraud Rate (%): Irisan Status Hunian x Device OS (Top Segmen)", fontsize=12.5, fontweight="bold", pad=12)
    for i in range(len(piv.index)):
        for j in range(len(piv.columns)):
            val = piv.values[i, j]
            txt = f"{val:.2f}%" if val > 0 else "-"
            color = "#0B1120" if val > 4.0 else TEXT
            ax.text(j, i, txt, ha="center", va="center", color=color, fontsize=10, fontweight="bold")
    cbar = fig.colorbar(im, ax=ax)
    cbar.set_label("Fraud Rate (%)", color=TEXT)
    cbar.ax.yaxis.set_tick_params(color=MUTED)
    plt.setp(plt.getp(cbar.ax.axes, "yticklabels"), color=MUTED)
    fig.tight_layout(pad=2.0)
    out = VIZ_DIR / "eda_housing_device_heatmap.png"
    fig.savefig(out, dpi=200, facecolor=BG)
    plt.close(fig)
    print("Saved", out)


if __name__ == "__main__":
    chart_temporal_trend()
    chart_categorical_drivers()
    chart_risk_segmentation_and_credit()
    chart_housing_device_heatmap()
