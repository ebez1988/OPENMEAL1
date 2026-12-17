from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="OpenMEAL | MEAL Data Toolkit", page_icon="📊", layout="wide")
st.title("📊 OpenMEAL")
st.caption("Open-source starter toolkit for MEAL data quality and indicator tracking")
st.warning("Prototype: use synthetic or anonymised data only. Uploaded data is processed in this session.")

DATA_DIR = Path(__file__).parent / "data"
sample_data = pd.read_csv(DATA_DIR / "sample_beneficiaries.csv")
sample_indicators = pd.read_csv(DATA_DIR / "sample_indicators.csv")

tab1, tab2, tab3 = st.tabs(["Data Quality", "Indicator Tracker", "About"])

with tab1:
    st.subheader("Dataset quality review")
    uploaded = st.file_uploader("Upload a CSV file", type=["csv"])
    df = pd.read_csv(uploaded) if uploaded else sample_data.copy()
    if not uploaded:
        st.caption("Bundled synthetic sample dataset shown. Upload a CSV to analyse it.")

    a, b, c = st.columns(3)
    a.metric("Rows", f"{len(df):,}")
    b.metric("Columns", f"{len(df.columns):,}")
    c.metric("Exact duplicate rows", f"{int(df.duplicated().sum()):,}")

    missing = df.isna().sum().rename("missing_count").to_frame()
    missing["missing_percent"] = (missing["missing_count"] / max(len(df), 1) * 100).round(1)
    missing.index.name = "column"
    st.markdown("#### Missing values by column")
    st.dataframe(missing.reset_index(), use_container_width=True, hide_index=True)

    candidates = [c for c in df.columns if c.lower() in {"id", "beneficiary_id", "participant_id", "record_id"}]
    options = ["None"] + candidates + [c for c in df.columns if c not in candidates]
    id_col = st.selectbox("Unique ID column (optional)", options)
    if id_col != "None":
        repeated = df[id_col].astype(str).duplicated(keep=False)
        st.metric("Records with repeated ID", int(repeated.sum()))
        if repeated.any():
            st.warning("Repeated IDs detected. Review these records.")
            st.dataframe(df.loc[repeated], use_container_width=True, hide_index=True)

    st.markdown("#### Dataset preview")
    st.dataframe(df.head(100), use_container_width=True, hide_index=True)
    report = missing.reset_index()
    report["exact_duplicate_rows_in_dataset"] = int(df.duplicated().sum())
    st.download_button("Download missing-value report (CSV)", report.to_csv(index=False).encode("utf-8"), "openmeal_data_quality_report.csv", "text/csv")

with tab2:
    st.subheader("Indicator progress")
    uploaded_indicators = st.file_uploader("Upload indicator tracker CSV", type=["csv"], key="indicators")
    indicators = pd.read_csv(uploaded_indicators) if uploaded_indicators else sample_indicators.copy()
    required = {"indicator", "baseline", "target", "actual"}
    if not required.issubset(indicators.columns):
        st.error("Tracker must include: indicator, baseline, target, actual.")
    else:
        indicators["progress_percent"] = indicators.apply(
            lambda r: round(float(r["actual"]) / float(r["target"]) * 100, 1)
            if pd.notna(r["target"]) and float(r["target"]) != 0 else None, axis=1)
        st.dataframe(indicators, use_container_width=True, hide_index=True)
        st.bar_chart(indicators.set_index("indicator")["progress_percent"])
        st.download_button("Download indicator tracker (CSV)", indicators.to_csv(index=False).encode("utf-8"), "openmeal_indicator_progress.csv", "text/csv")
        st.caption("Validate indicator definitions, disaggregation, and whether higher values are better before interpreting progress.")

with tab3:
    st.markdown("""
### What is OpenMEAL?
A community-oriented starter for practical MEAL workflows in development programmes.

**Current modules:** dataset quality checks, indicator target tracking, CSV downloads.

**Limitations:** early prototype, not a secure beneficiary MIS or validated impact-evaluation system. It does not infer causality or replace professional data-quality review.

**Vision:** reusable, accessible, privacy-conscious tools that help organisations improve evidence quality and use data for learning and accountability.
""")
