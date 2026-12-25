"""Universal Data Analytics Dashboard with reusable charts and CSV upload."""

import re
import warnings

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

import charts_upload as C
import filters as F


st.set_page_config(
    page_title="Cinema Analytics | Universal Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Premium dark-purple styling ----------
st.markdown(
    """
    <style>
    :root {
        --accent: #a78bfa;
        --accent2: #c4b5fd;
        --panel: #171522;
        --panel2: #211d31;
        --muted: #aaa5bd;
    }
    .stApp {
        background:
            radial-gradient(circle at 82% 0%, rgba(124, 58, 237, .13), transparent 28%),
            #0e0d14;
        color: #f5f3ff;
    }
    [data-testid="stHeader"] { background: rgba(14,13,20,.85); }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #171522 0%, #11101a 100%);
        border-right: 1px solid rgba(167,139,250,.20);
    }
    [data-testid="stSidebar"] * { color: #f1effa; }
    [data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] {
        background: #f4f1fa !important;
        border: 1px dashed #a78bfa !important;
    }
    [data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] *,
    [data-testid="stSidebar"] [data-testid="stFileUploaderDropzoneInstructions"],
    [data-testid="stSidebar"] [data-testid="stFileUploaderFileName"],
    [data-testid="stSidebar"] [data-testid="stFileUploaderFileName"] * {
        color: #24212b !important;
    }
    [data-testid="stSidebar"] [data-testid="stFileUploaderFile"] {
        background: #f4f1fa !important;
        border: 1px solid #d8cafa !important;
        border-radius: 8px !important;
    }
    .main .block-container { padding-top: 2rem; padding-bottom: 3rem; max-width: 1500px; }
    h1, h2, h3 { color: #f7f4ff !important; letter-spacing: -.4px; }
    p, label, .stMarkdown { color: #ddd8eb; }
    [data-testid="stMetric"] {
        background: linear-gradient(145deg, #211d31, #171522);
        border: 1px solid rgba(167,139,250,.28);
        border-radius: 16px;
        padding: 18px 18px 14px;
        box-shadow: 0 8px 24px rgba(0,0,0,.18);
        min-height: 112px;
    }
    [data-testid="stMetricLabel"] { color: #c4b5fd !important; }
    [data-testid="stMetricValue"] { color: #ffffff !important; }
    [data-testid="stVerticalBlockBorderWrapper"] {
        border-color: rgba(167,139,250,.20) !important;
        border-radius: 14px;
    }
    div[data-testid="stSelectbox"] > div,
    div[data-testid="stMultiSelect"] > div,
    div[data-testid="stTextInput"] > div,
    div[data-testid="stDateInput"] > div {
        background: #211d31;
        border-radius: 10px;
    }
    .stButton > button, .stDownloadButton > button {
        border: 1px solid rgba(196,181,253,.45);
        background: linear-gradient(100deg, #6d28d9, #8b5cf6);
        color: white;
        border-radius: 10px;
        font-weight: 650;
        min-height: 42px;
    }
    .stButton > button:hover, .stDownloadButton > button:hover {
        border-color: #ddd6fe;
        color: white;
        background: linear-gradient(100deg, #7c3aed, #a78bfa);
    }
    [data-testid="stAlert"] { border-radius: 12px; }
    .hero {
        padding: 26px 28px;
        border-radius: 20px;
        border: 1px solid rgba(167,139,250,.30);
        background: linear-gradient(115deg, rgba(91,33,182,.28), rgba(33,29,49,.92));
        margin-bottom: 22px;
    }
    .hero-kicker {
        color: #c4b5fd; font-size: .82rem; font-weight: 700;
        letter-spacing: 2px; text-transform: uppercase;
    }
    .hero h1 { margin: 8px 0 5px; font-size: 2.25rem; }
    .hero p { color: #c8c2d8; margin: 0; }
    .section-note { color: #aaa5bd; margin-top: -10px; margin-bottom: 16px; }
    hr { border-color: rgba(167,139,250,.18); }

    /* Readable sidebar controls: white fields, dark text and dark dropdown menus. */
    [data-testid="stSidebar"] input,
    [data-testid="stSidebar"] textarea,
    [data-testid="stSidebar"] [data-baseweb="input"] input,
    [data-testid="stSidebar"] [data-baseweb="select"] > div,
    [data-testid="stSidebar"] [data-baseweb="select"] input {
        color: #171522 !important;
        -webkit-text-fill-color: #171522 !important;
        background-color: #ffffff !important;
        caret-color: #171522 !important;
    }
    [data-testid="stSidebar"] [data-baseweb="select"] svg {
        fill: #171522 !important;
        color: #171522 !important;
    }
    [data-testid="stSidebar"] [data-baseweb="popover"],
    [data-testid="stSidebar"] [role="listbox"],
    [data-testid="stSidebar"] [role="option"],
    [data-testid="stSidebar"] ul {
        background-color: #ffffff !important;
        color: #171522 !important;
    }
    [data-testid="stSidebar"] [role="option"] *,
    [data-testid="stSidebar"] [role="listbox"] * {
        color: #171522 !important;
    }
    [data-testid="stSidebar"] input::placeholder,
    [data-testid="stSidebar"] textarea::placeholder {
        color: #625d70 !important;
        -webkit-text-fill-color: #625d70 !important;
        opacity: 1 !important;
    }
    [data-testid="stSidebar"] [data-baseweb="tag"] {
        background-color: #e9ddff !important;
    }
    [data-testid="stSidebar"] [data-baseweb="tag"] * {
        color: #24133f !important;
    }

    /* Date picker readable text */
    [data-testid="stSidebar"] [data-testid="stDateInput"] input {
        background-color: #ffffff !important;
        color: #171522 !important;
        -webkit-text-fill-color: #171522 !important;
        caret-color: #171522 !important;
    }
    [data-testid="stSidebar"] [data-testid="stDateInput"] button {
        color: #171522 !important;
    }
    [data-testid="stDateInput"] [data-baseweb="calendar"] {
        background-color: #ffffff !important;
        color: #171522 !important;
    }
    [data-testid="stDateInput"] [data-baseweb="calendar"] * {
        color: #171522 !important;
    }

    /* Fix date input text visibility */
    [data-testid="stDateInput"] input,
    [data-testid="stDateInput"] input[type="date"] {
        color: #171522 !important;
        -webkit-text-fill-color: #171522 !important;
        color-scheme: light !important;
        background: #ffffff !important;
        opacity: 1 !important;
    }
    [data-testid="stDateInput"] input::-webkit-datetime-edit,
    [data-testid="stDateInput"] input::-webkit-datetime-edit-fields-wrapper,
    [data-testid="stDateInput"] input::-webkit-datetime-edit-text,
    [data-testid="stDateInput"] input::-webkit-datetime-edit-month-field,
    [data-testid="stDateInput"] input::-webkit-datetime-edit-day-field,
    [data-testid="stDateInput"] input::-webkit-datetime-edit-year-field {
        color: #171522 !important;
        -webkit-text-fill-color: #171522 !important;
    }
    [data-testid="stDateInput"] [data-baseweb="input"] * {
        color: #171522 !important;
        -webkit-text-fill-color: #171522 !important;
    }

    /* Strong Date Picker visibility fix */
    [data-testid="stSidebar"] [data-testid="stDateInput"] input,
    [data-testid="stSidebar"] [data-testid="stDateInput"] [data-baseweb="input"],
    [data-testid="stSidebar"] [data-testid="stDateInput"] [data-baseweb="input"] *,
    [data-testid="stSidebar"] [data-testid="stDateInput"] [role="presentation"],
    [data-testid="stSidebar"] [data-testid="stDateInput"] [role="presentation"] * {
        color: #171522 !important;
        -webkit-text-fill-color: #171522 !important;
        background-color: #ffffff !important;
        opacity: 1 !important;
    }
    [data-testid="stSidebar"] [data-testid="stDateInput"] label {
        color: #c4b5fd !important;
        -webkit-text-fill-color: #c4b5fd !important;
    }
    [data-testid="stSidebar"] [data-testid="stDateInput"] input::-webkit-datetime-edit,
    [data-testid="stSidebar"] [data-testid="stDateInput"] input::-webkit-datetime-edit-fields-wrapper,
    [data-testid="stSidebar"] [data-testid="stDateInput"] input::-webkit-datetime-edit-text,
    [data-testid="stSidebar"] [data-testid="stDateInput"] input::-webkit-datetime-edit-month-field,
    [data-testid="stSidebar"] [data-testid="stDateInput"] input::-webkit-datetime-edit-day-field,
    [data-testid="stSidebar"] [data-testid="stDateInput"] input::-webkit-datetime-edit-year-field {
        color: #171522 !important;
        -webkit-text-fill-color: #171522 !important;
    }

    /* Streamlit segmented date input fix */
    [data-testid="stSidebar"] [data-testid="stDateInputField"],
    [data-testid="stSidebar"] [data-testid="stDateInputField"] *,
    [data-testid="stSidebar"] [data-testid="stDateInputField"] [data-type] {
        color: #171522 !important;
        -webkit-text-fill-color: #171522 !important;
        opacity: 1 !important;
    }
    [data-testid="stSidebar"] [data-testid="stDateInputField"] {
        background-color: #ffffff !important;
    }
    [data-testid="stDateInput"] button {
        color: #171522 !important;
    }
    /* Responsive layout for laptops and smaller screens */
    @media (max-width: 900px) {
        .main .block-container {
            padding-left: 1.25rem;
            padding-right: 1.25rem;
        }
        .hero {
            padding: 22px 20px;
        }
        .hero h1 {
            font-size: 1.8rem;
            overflow-wrap: anywhere;
        }
        [data-testid="stMetric"] {
            padding: 14px;
            min-height: 100px;
        }
    }
    @media (max-width: 600px) {
        .main .block-container {
            padding-left: 0.75rem;
            padding-right: 0.75rem;
        }
        .hero {
            padding: 18px 14px;
            border-radius: 14px;
        }
        .hero h1 {
            font-size: 1.45rem;
            line-height: 1.3;
        }
        .hero p {
            font-size: 0.9rem;
            overflow-wrap: anywhere;
        }
        [data-testid="stMetric"] {
            padding: 12px;
            min-height: 90px;
        }
        [data-testid="stMetricValue"] {
            font-size: 1.35rem;
            overflow-wrap: anywhere;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------- Helpers ----------
@st.cache_data(show_spinner=False)
def load_original():
    return F.clean_data(F.load_raw("data/movies.csv"))



def prepare_upload(raw):
    df = raw.copy()
    report = {"rows_raw": len(df), "cols_raw": len(df.columns)}

    df.columns = [
        re.sub(r"_+", "_", re.sub(r"[^a-zA-Z0-9]+", "_", str(c).strip().lower())).strip("_")
        or f"column_{i+1}"
        for i, c in enumerate(df.columns)
    ]

    seen = {}
    names = []
    for col in df.columns:
        seen[col] = seen.get(col, 0) + 1
        names.append(col if seen[col] == 1 else f"{col}_{seen[col]}")
    df.columns = names

    df = df.dropna(how="all").dropna(axis=1, how="all")
    report["missing_before"] = int(df.isna().sum().sum())

    for col in df.select_dtypes(include=["object", "string"]).columns:
        df[col] = df[col].astype("string").str.strip()
        df[col] = df[col].replace("", pd.NA)

    for col in list(df.select_dtypes(include=["object", "string"]).columns):
        name = col.lower()
        values = df[col].dropna()
        if values.empty:
            continue

        if "year" in name:
            converted = pd.to_numeric(values, errors="coerce")
            if converted.notna().mean() >= 0.70:
                df[col] = pd.to_numeric(df[col], errors="coerce")
            continue

        if any(hint in name for hint in ("date", "time", "released", "created")):
            converted = pd.to_datetime(values, errors="coerce")
            if converted.notna().mean() >= 0.70:
                df[col] = pd.to_datetime(df[col], errors="coerce")

    for col in list(df.select_dtypes(include=["object", "string"]).columns):
        cleaned = df[col].astype("string").str.replace(",", "", regex=False)
        converted = pd.to_numeric(cleaned, errors="coerce")
        if len(df) and converted.notna().mean() >= 0.85:
            df[col] = converted

    report["missing_after"] = int(df.isna().sum().sum())
    report["rows_clean"] = len(df)
    report["cols_clean"] = len(df.columns)
    return df.reset_index(drop=True), report




def detect_types(df):
    dates = [
        c for c in df.columns
        if pd.api.types.is_datetime64_any_dtype(df[c])
    ]

    numeric = [
        c for c in df.select_dtypes(include="number").columns
        if df[c].nunique(dropna=True) > 1
    ]

    priority = ("genre", "category", "type", "status", "country", "region")
    categorical = []

    for c in df.columns:
        name = c.lower()
        excluded = any(x in name for x in ("url", "email", "uuid", "link", "address"))
        if excluded or c in dates or c in numeric:
            continue

        if (pd.api.types.is_object_dtype(df[c])
                or pd.api.types.is_string_dtype(df[c])
                or isinstance(df[c].dtype, pd.CategoricalDtype)):
            count = df[c].nunique(dropna=True)
            if 1 < count <= min(100, max(30, len(df) // 2)):
                categorical.append(c)

    categorical.sort(
        key=lambda c: (
            not any(word in c.lower() for word in priority),
            any(word in c.lower() for word in ("title", "name", "description")),
            c.lower()
        )
    )

    numeric.sort(
        key=lambda c: (
            not any(word in c.lower() for word in
                    ("rating", "score", "budget", "revenue", "gross", "votes", "runtime")),
            "year" in c.lower(),
            c.lower()
        )
    )

    text = [
        c for c in df.select_dtypes(include=["object", "string"]).columns
        if c not in categorical
    ]

    return dates, numeric, categorical, text



def reset_dashboard_filters():
    # A new key version makes Streamlit recreate all filter and chart controls
    # with their declared defaults. Dataset mode and uploaded file are preserved.
    st.session_state["dashboard_reset_version"] = (
        int(st.session_state.get("dashboard_reset_version", 0)) + 1
    )


def safe_chart(container, title, function, data, *args):
    with container:
        st.markdown(f"#### {title}")
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                fig = function(data, *args)
            st.pyplot(fig, width="stretch")
            plt.close(fig)
        except Exception as error:
            st.error(f"Chart error: {error}")
            st.warning("This chart cannot be displayed with the current selections or data. Try different columns or filters.")

# ---------- Sidebar: dataset and filters ----------
st.sidebar.markdown("## 📊 Dashboard Menu")
mode = st.sidebar.radio(
    "Select Dataset",
    ["Original Movies Dataset", "Upload Your Own CSV"],
    key="dataset_mode",
)

uploaded = None
if mode == "Original Movies Dataset":
    df, report = load_original()
    dataset_name = "Movies & Bechdel Dataset"
else:
    uploaded = st.sidebar.file_uploader("Upload CSV file", type=["csv"], key="uploaded_csv")
    if uploaded is None:
        st.markdown(
            """
            <div class="hero">
              <div class="hero-kicker">Universal data workspace</div>
              <h1>📊 Universal Data Analytics Dashboard</h1>
              <p>Explore the Movies dataset or upload your own CSV to generate interactive visualizations.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.info("Upload a CSV file from the sidebar to begin exploring your data.")
        st.stop()
    try:
        raw = pd.read_csv(uploaded)
        if raw.empty:
            st.error("The uploaded CSV contains no data.")
            st.stop()
        df, report = prepare_upload(raw)
        dataset_name = uploaded.name
    except Exception as error:
        st.error(f"Could not read this CSV file: {error}")
        st.stop()

if df.empty:
    st.error("No usable data was found in this dataset.")
    st.stop()

DATE_COLS, NUM_COLS, CAT_COLS, TEXT_COLS = detect_types(df)

# Internal fallback hue lets numeric-only datasets use hue-based charts.
chart_df = df.copy()
chart_cats = CAT_COLS.copy()
if not chart_cats:
    chart_df["_all_records"] = "All Records"
    chart_cats = ["_all_records"]

st.sidebar.divider()
st.sidebar.markdown("## 🔎 Filters")
st.sidebar.button(
    "↻ Reset All Filters",
    use_container_width=True,
    on_click=reset_dashboard_filters,
)

# All filter/chart widgets use this version. Reset increments it, so every
# widget returns to its original default, including scatter X/Y and heatmap fields.
widget_version = int(st.session_state.get("dashboard_reset_version", 0))

filtered = chart_df.copy()

if DATE_COLS:
    date_col = st.sidebar.selectbox(
        "Date column", ["None"] + DATE_COLS, key=f"filter_date_col_{widget_version}"
    )
    if date_col != "None":
        valid_dates = filtered[date_col].dropna()
        if not valid_dates.empty:
            dmin, dmax = valid_dates.min().date(), valid_dates.max().date()
            date_range = st.sidebar.date_input(
                "Date range",
                value=(dmin, dmax),
                min_value=dmin,
                max_value=dmax,
                key=f"filter_date_range_{widget_version}",
            )
            if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
                filtered = filtered[
                    filtered[date_col].between(
                        pd.Timestamp(date_range[0]),
                        pd.Timestamp(date_range[1]) + pd.Timedelta(days=1) - pd.Timedelta(microseconds=1),
                    )
                ]

if CAT_COLS:
    cat_col = st.sidebar.selectbox(
        "Category column", ["None"] + CAT_COLS, key=f"filter_category_col_{widget_version}"
    )
    if cat_col != "None":
        values = sorted(filtered[cat_col].dropna().astype(str).unique().tolist())
        selected = st.sidebar.multiselect(
            f"Choose {cat_col}", values, key=f"filter_category_values_{widget_version}"
        )
        if selected:
            filtered = filtered[filtered[cat_col].astype(str).isin(selected)]

if NUM_COLS:
    slider_col = st.sidebar.selectbox(
        "Numeric column", ["None"] + NUM_COLS, key=f"filter_numeric_col_{widget_version}"
    )
    if slider_col != "None":
        series = filtered[slider_col].dropna()
        if not series.empty:
            low, high = float(series.min()), float(series.max())
            if low < high:
                limits = st.sidebar.slider(
                    f"{slider_col} range",
                    min_value=low,
                    max_value=high,
                    value=(low, high),
                    key=f"filter_numeric_range_{widget_version}",
                )
                filtered = filtered[filtered[slider_col].between(*limits)]

search_cols = list(dict.fromkeys(CAT_COLS + TEXT_COLS))
if search_cols:
    query = st.sidebar.text_input("Search dataset", key=f"filter_search_{widget_version}")
    if query:
        mask = pd.Series(False, index=filtered.index)
        for col in search_cols:
            mask |= filtered[col].astype(str).str.contains(
                query, case=False, na=False, regex=False
            )
        filtered = filtered[mask]

st.sidebar.caption(f"{len(filtered):,} of {len(df):,} rows match")

# ---------- Main dashboard header ----------
st.markdown(
    f"""
    <div class="hero">
      <div class="hero-kicker">Interactive data exploration</div>
      <h1>🎬 Cinema Analytics & Universal Data Dashboard</h1>
      <p><span style="color:#ffffff; font-weight:700; background:rgba(124,58,237,0.28); padding:5px 10px; border:1px solid rgba(196,181,253,0.35); border-radius:6px;">{dataset_name}</span> <span style="color:#ddd8eb;">· Explore patterns, distributions, trends and relationships in your data.</span></p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- KPI cards ----------
if mode == "Original Movies Dataset" and all(c in filtered.columns for c in ["imdb_rating", "budget_m", "intgross_m", "runtime_min", "bechdel_result"]):
    st.markdown("### Movie Insights")
    row1 = st.columns(2)
    row1[0].metric("Total Movies", f"{len(filtered):,}")
    row1[1].metric("Average IMDb Rating", f"{filtered['imdb_rating'].mean():.2f}" if filtered["imdb_rating"].notna().any() else "N/A")

    row2 = st.columns(2)
    row2[0].metric("Average Budget", f"${filtered['budget_m'].mean():,.1f}M" if filtered["budget_m"].notna().any() else "N/A")
    row2[1].metric("Average Worldwide Gross", f"${filtered['intgross_m'].mean():,.1f}M" if filtered["intgross_m"].notna().any() else "N/A")

    bechdel = filtered["bechdel_result"].dropna()
    pass_rate = bechdel.eq("Pass").mean() * 100 if not bechdel.empty else None
    row3 = st.columns(2)
    row3[0].metric("Bechdel Pass Rate", f"{pass_rate:.1f}%" if pass_rate is not None else "N/A")
    row3[1].metric("Average Runtime", f"{filtered['runtime_min'].mean():.1f} min" if filtered["runtime_min"].notna().any() else "N/A")
else:
    st.markdown("### Dataset at a Glance")
    row1 = st.columns(2)
    row1[0].metric("Rows Matched", f"{len(filtered):,}")
    row1[1].metric("Total Rows", f"{len(df):,}")

    row2 = st.columns(2)
    row2[0].metric("Total Columns", f"{len(df.columns):,}")
    row2[1].metric("Numeric Fields", f"{len(NUM_COLS):,}")

    row3 = st.columns(2)
    row3[0].metric("Category Fields", f"{len(CAT_COLS):,}")
    row3[1].metric("Missing Values", f"{int(df.isna().sum().sum()):,}")

if filtered.empty:
    st.warning("No records match the selected filters. Use Reset All Filters to restore the data.")
    st.stop()

# The charts receive the temporary category column only when needed.
filtered_chart = filtered.copy()
if "_all_records" in chart_cats and "_all_records" not in filtered_chart.columns:
    filtered_chart["_all_records"] = "All Records"

st.divider()

# ---------- 1. Composition ----------
st.markdown("### 01 · Composition")
st.markdown('<div class="section-note">Understand how records are distributed across categories.</div>', unsafe_allow_html=True)
if chart_cats:
    a, b = st.columns(2)
    pie_cat = st.selectbox("Pie chart category", chart_cats, key=f"chart_pie_category_{widget_version}")
    count_cat = st.selectbox("Count plot category", chart_cats, key=f"chart_count_category_{widget_version}")
    safe_chart(a, "Category Share · Pie Chart", C.pie_chart, filtered_chart, pie_cat)
    safe_chart(b, "Category Frequency · Count Plot", C.count_plot, filtered_chart, count_cat)

# ---------- 2. Distributions ----------
st.divider()
st.markdown("### 02 · Distributions")
st.markdown('<div class="section-note">Explore the spread and variation of numeric values.</div>', unsafe_allow_html=True)
if NUM_COLS:
    a, b = st.columns(2)
    hist_col = st.selectbox("Histogram column", NUM_COLS, key=f"chart_hist_column_{widget_version}")
    safe_chart(a, "Numeric Distribution · Histogram", C.histogram, filtered_chart, hist_col)
    if chart_cats:
        violin_num = st.selectbox("Violin numeric column", NUM_COLS, key=f"chart_violin_num_{widget_version}")
        violin_cat = st.selectbox("Violin category", chart_cats, key=f"chart_violin_cat_{widget_version}")
        safe_chart(b, "Value Spread · Violin Plot", C.violin_plot, filtered_chart, violin_cat, violin_num)

    if chart_cats:
        c, d = st.columns(2)
        box_num = st.selectbox("Box plot numeric column", NUM_COLS, key=f"chart_box_num_{widget_version}")
        box_cat = st.selectbox("Box plot category", chart_cats, key=f"chart_box_cat_{widget_version}")
        safe_chart(c, "Range & Outliers · Box Plot", C.box_plot, filtered_chart, box_cat, box_num)
        bar_num = st.selectbox("Bar chart numeric column", NUM_COLS, key=f"chart_bar_num_{widget_version}")
        bar_cat = st.selectbox("Bar chart category", chart_cats, key=f"chart_bar_cat_{widget_version}")
        safe_chart(d, "Category Comparison · Bar Chart", C.bar_chart, filtered_chart, bar_cat, bar_num)
else:
    st.info("Distribution charts need at least one numeric column.")

# ---------- 3. Trends ----------
st.divider()
st.markdown("### 03 · Trends Over Time")
st.markdown('<div class="section-note">Track how numeric values change across dates.</div>', unsafe_allow_html=True)
if DATE_COLS and NUM_COLS:
    a, b = st.columns(2)
    trend_date = st.selectbox("Trend date column", DATE_COLS, key=f"chart_trend_date_{widget_version}")
    trend_num = st.selectbox("Line chart numeric column", NUM_COLS, key=f"chart_line_num_{widget_version}")
    safe_chart(a, "Time Trend · Line Chart", C.line_chart, filtered_chart, trend_date, trend_num)
    safe_chart(b, "Time Pattern · Area Chart", C.area_chart, filtered_chart, trend_date)
else:
    st.info("Line and Area charts need both a date column and a numeric column.")

# ---------- 4. Relationships ----------
st.divider()
st.markdown("### 04 · Relationships")
st.markdown('<div class="section-note">Compare numeric variables and inspect their correlations.</div>', unsafe_allow_html=True)
if len(NUM_COLS) >= 2:
    a, b = st.columns(2)
    scatter_x = st.selectbox("Scatter X-axis", NUM_COLS, key=f"chart_scatter_x_{widget_version}")
    scatter_y = st.selectbox(
        "Scatter Y-axis", NUM_COLS,
        index=min(1, len(NUM_COLS) - 1), key=f"chart_scatter_y_{widget_version}"
    )
    hue_col = st.selectbox("Scatter category", chart_cats, key=f"chart_scatter_hue_{widget_version}")
    if scatter_x == scatter_y:
        a.info("Select different X and Y columns for Scatter Plot.")
    else:
        safe_chart(a, "Variable Relationship · Scatter Plot", C.scatter_plot, filtered_chart, scatter_x, scatter_y, hue_col)

    heat_cols = st.multiselect(
        "Heatmap numeric columns",
        NUM_COLS,
        default=NUM_COLS[:min(6, len(NUM_COLS))],
        key=f"chart_heatmap_cols_{widget_version}",
    )
    if len(heat_cols) >= 2:
        safe_chart(b, "Correlation Matrix · Heatmap", C.heatmap, filtered_chart, heat_cols)
    else:
        b.info("Select at least two numeric columns for the heatmap.")
else:
    st.info("Scatter Plot and Heatmap need at least two numeric columns.")

# ---------- 5. Bonus bubble ----------
st.divider()
st.markdown("### 05 · Bonus Visualization")
st.markdown('<div class="section-note">Explore three numeric dimensions in one interactive-style view.</div>', unsafe_allow_html=True)
if len(NUM_COLS) >= 3:
    a, b = st.columns(2)
    bubble_x = st.selectbox("Bubble X-axis", NUM_COLS, key=f"chart_bubble_x_{widget_version}")
    bubble_y = st.selectbox("Bubble Y-axis", NUM_COLS, index=1, key=f"chart_bubble_y_{widget_version}")
    bubble_size = st.selectbox("Bubble size", NUM_COLS, index=2, key=f"chart_bubble_size_{widget_version}")
    bubble_hue = st.selectbox("Bubble category", chart_cats, key=f"chart_bubble_hue_{widget_version}")
    if len({bubble_x, bubble_y, bubble_size, bubble_hue}) < 4:
        a.info("Choose different columns for Bubble X, Y, Size and Category.")
    else:
        safe_chart(a, "Multi-variable Analysis · Bubble Chart", C.bubble_chart, filtered_chart, bubble_x, bubble_y, bubble_size, bubble_hue)
else:
    st.info("Bubble Chart needs at least three numeric columns.")

# ---------- Data preview and export ----------
st.divider()
with st.expander("🧹 Data Cleaning Report"):
    st.json(report)

with st.expander("📋 Dataset Preview"):
    st.dataframe(filtered.head(1000), use_container_width=True)
    st.download_button(
        "⬇ Download Filtered CSV",
        filtered.to_csv(index=False).encode("utf-8"),
        file_name="filtered_dataset.csv",
        mime="text/csv",
        use_container_width=True,
    )

st.caption("Universal Data Analytics Dashboard · Python · Pandas · Streamlit · Matplotlib · Seaborn")
