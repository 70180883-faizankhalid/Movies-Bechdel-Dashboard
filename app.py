
"""app.py - Movies & Bechdel Test interactive dashboard.
Run: streamlit run app.py
"""
import glob
import os

import matplotlib.pyplot as plt
import streamlit as st

import charts as C
import filters as F

st.set_page_config(
    page_title="Movies Dashboard",
    page_icon="🎬",
    layout="wide"
)

st.markdown("""
<style>
.block-container {padding-top: 1.5rem;}
.kpi {
    background:#f5f3ff;
    border-left:5px solid #7c3aed;
    padding:12px 14px;
    border-radius:8px;
    min-height:92px;
}
.kpi h4 {
    margin:0;
    font-size:0.85rem;
    color:#555;
    font-weight:600;
}
.kpi p {
    margin:2px 0 0 0;
    font-size:1.35rem;
    font-weight:700;
    color:#111;
}
.kpi small {color:#666;}
h2, h3 {color:#4c1d95;}
</style>
""", unsafe_allow_html=True)

# ---------- load + clean ----------
DATA_FILE = (
    glob.glob(os.path.join("data", "*.csv"))
    or ["data/movies.csv"]
)[0]


@st.cache_data(show_spinner="Loading and cleaning data...")
def get_data(path):
    return F.clean_data(F.load_raw(path))


def pick(preferred, available, fallback_index=0):
    for p in preferred:
        if p in available:
            return p
    return available[min(fallback_index, len(available) - 1)]


df, report = get_data(DATA_FILE)

types = F.column_types(df)
DATE = types["date"]
NUM = types["numeric"]
CAT = types["categorical"]

NUM_SHOW = [
    c for c in NUM
    if c not in (
        "budget", "domgross", "intgross",
        "budget_2013", "domgross_2013",
        "intgross_2013", "release_year"
    )
]

RATING = pick(["imdb_rating", "track_popularity"], NUM_SHOW)

# ---------- header ----------
st.title("🎬 Cinema Analytics: Movies & the Bechdel Test")

st.caption(
    "An interactive analysis of 1,591 movies released between 1970 and 2013. "
    "Explore movie genres, financial performance, IMDb ratings, and gender "
    "representation through the Bechdel Test. Use the sidebar filters to "
    "explore patterns and discover insights."
)

# ---------- sidebar filters with reset ----------
def reset_filters():
    st.session_state["filter_version"] = (
        st.session_state.get("filter_version", 0) + 1
    )


version = st.session_state.get("filter_version", 0)

st.sidebar.header("🔎 Filters")

st.sidebar.button(
    "↺ Reset all filters",
    on_click=reset_filters,
    width="stretch"
)

f = {}

if DATE:
    dmin = df[DATE].min().date()
    dmax = df[DATE].max().date()

    f["date_col"] = DATE

    f["date_range"] = st.sidebar.date_input(
        "Release date range",
        value=(dmin, dmax),
        min_value=dmin,
        max_value=dmax,
        key=f"f_date_{version}"
    )

cat_col = pick(["primary_genre", "playlist_genre"], CAT)

f["category_col"] = cat_col

f["category_vals"] = st.sidebar.multiselect(
    f"Category: {cat_col}",
    sorted(df[cat_col].unique()),
    key=f"f_cat_{version}"
)

multi_col = pick(
    ["rated", "bechdel_detail"],
    [c for c in CAT if c != cat_col]
)

f["multi_col"] = multi_col

f["multi_vals"] = st.sidebar.multiselect(
    f"Multi-select: {multi_col}",
    sorted(df[multi_col].unique()),
    key=f"f_multi_{version}"
)

slider_col = st.sidebar.selectbox(
    "Numeric slider column",
    NUM_SHOW,
    index=NUM_SHOW.index(RATING),
    key=f"f_slider_col_{version}"
)

lo = float(df[slider_col].min())
hi = float(df[slider_col].max())

f["slider_col"] = slider_col

f["slider_range"] = st.sidebar.slider(
    f"{slider_col} range",
    min_value=lo,
    max_value=hi,
    value=(lo, hi),
    key=f"f_slider_{slider_col}_{version}"
)

search_cols = [
    c for c in ("title", "director", "actors")
    if c in df.columns
] or types["text"][:3]

f["search_cols"] = search_cols

f["search"] = st.sidebar.text_input(
    "Search (title / director / actor)",
    key=f"f_search_{version}"
)

data = F.apply_filters(df, f)

st.sidebar.markdown(
    f"**{len(data):,}** of {len(df):,} movies match"
)

if data.empty:
    st.warning(
        "No movies match these filters. "
        "Click Reset all filters in the sidebar."
    )

# ---------- KPI cards ----------
def kpi(col, title, value, sub=""):
    col.markdown(
        f'<div class="kpi"><h4>{title}</h4>'
        f'<p>{value}</p><small>{sub}</small></div>',
        unsafe_allow_html=True
    )


k = st.columns(6)

kpi(
    k[0],
    "Total movies",
    f"{len(data):,}",
    f"{len(data)/len(df):.0%} of dataset"
)

if not data.empty:

    kpi(
        k[1],
        f"Avg {RATING}",
        f"{data[RATING].mean():.2f}",
        "out of 10"
    )

    if "budget_m" in data:
        kpi(
            k[2],
            "Avg budget",
            f"${data['budget_m'].mean():.1f}M",
            "2013 dollars"
        )

    if "bechdel_result" in data:
        kpi(
            k[3],
            "Pass Bechdel test",
            f"{(data['bechdel_result'] == 'Pass').mean():.0%}",
            "of filtered movies"
        )

    if "intgross_m" in data:
        top = data.loc[data["intgross_m"].idxmax()]
        kpi(
            k[4],
            "Highest grossing",
            f"${top['intgross_m']:,.0f}M",
            str(top["title"])[:28]
        )

    low = data.loc[data[RATING].idxmin()]
    kpi(
        k[5],
        "Lowest rated",
        f"{low[RATING]:.1f}",
        str(low["title"])[:28]
    )

st.write("")


def show(col, fig):
    col.pyplot(fig, width="stretch")
    plt.close(fig)


def col_pick(prefs):
    return pick(prefs, NUM_SHOW)


# ---------- 1. Composition ----------
st.header("1. Composition")

a, b = st.columns(2)

show(a, C.pie_chart(data, cat_col))

count_col = pick(
    ["bechdel_detail", "rated"],
    [c for c in CAT if c != cat_col]
)

show(b, C.count_plot(data, count_col))

# ---------- 2. Distributions ----------
st.header("2. Distributions")

c1, c2 = st.columns(2)

hcol = c1.selectbox(
    "Histogram column",
    NUM_SHOW,
    index=NUM_SHOW.index(RATING),
    key=f"f_hist_col_{version}"
)

show(c1, C.histogram(data, hcol))

vcol = c2.selectbox(
    "Violin column",
    NUM_SHOW,
    index=NUM_SHOW.index(col_pick(["runtime_min"])),
    key=f"f_violin_col_{version}"
)

violin_cat = pick(["bechdel_result", "rated"], CAT)

show(c2, C.violin_plot(data, violin_cat, vcol))

d1, d2 = st.columns(2)

bcol = d1.selectbox(
    "Box plot column",
    NUM_SHOW,
    index=NUM_SHOW.index(col_pick(["budget_m"])),
    key=f"f_box_col_{version}"
)

show(d1, C.box_plot(data, cat_col, bcol))

bar_cat = pick(["primary_country", "decade"], CAT)

show(
    d2,
    C.bar_chart(data, bar_cat, col_pick(["intgross_m"]))
)

# ---------- 3. Trends over time ----------
st.header("3. Trends over time")

e1, e2 = st.columns(2)

tcol = e1.selectbox(
    "Line chart column",
    NUM_SHOW,
    index=NUM_SHOW.index(col_pick(["imdb_rating"])),
    key=f"f_line_col_{version}"
)

show(e1, C.line_chart(data, DATE, tcol))

show(e2, C.area_chart(data, DATE))

# ---------- 4. Relationships ----------
st.header("4. Relationships")

g1, g2 = st.columns(2)

sx = g1.selectbox(
    "Scatter X",
    NUM_SHOW,
    index=NUM_SHOW.index(col_pick(["budget_m"])),
    key=f"f_sx_{version}"
)

sy = g1.selectbox(
    "Scatter Y",
    NUM_SHOW,
    index=NUM_SHOW.index(col_pick(["intgross_m"])),
    key=f"f_sy_{version}"
)

hue = pick(["bechdel_result", cat_col], CAT)

show(g1, C.scatter_plot(data, sx, sy, hue))

corr_cols = [
    c for c in [
        "budget_m", "domgross_m", "intgross_m",
        "profit_m", "imdb_rating", "metascore",
        "imdb_votes", "runtime_min", "year"
    ]
    if c in data.columns
] or NUM_SHOW[:10]

show(g2, C.heatmap(data, corr_cols))

# ---------- 5. Bonus Bubble chart ----------
st.header("5. Bonus: Bubble chart")

bubble = C.bubble_chart(
    data,
    col_pick(["budget_m"]),
    col_pick(["imdb_rating"]),
    col_pick(["intgross_m"]),
    hue
)

st.pyplot(bubble, width="content")
plt.close(bubble)

# ---------- extras ----------
with st.expander("🧹 Data cleaning report"):
    st.json(report)

with st.expander("📄 Filtered data table"):

    show_cols = [
        c for c in (
            "title", "released", "primary_genre",
            "rated", "imdb_rating", "budget_m",
            "intgross_m", "bechdel_result", "director"
        )
        if c in data.columns
    ]

    table = data[show_cols].head(1000).copy()

    if "released" in table:
        table["released"] = table["released"].dt.date

    st.dataframe(table, width="stretch")

    st.download_button(
        "Download filtered CSV",
        data.to_csv(index=False).encode(),
        "filtered_movies.csv"
    )
