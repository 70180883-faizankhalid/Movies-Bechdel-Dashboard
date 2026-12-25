"""charts.py - all 10 required charts (+ bonus bubble). Each returns a Matplotlib figure."""
from __future__ import annotations

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

PALETTE = "mako_r"
ACCENT = "#7c3aed"
sns.set_theme(style="whitegrid", font_scale=1.0)


def _fig(w=6.4, h=4.0):
    return plt.subplots(figsize=(w, h))


def _empty(title, message="No data for current filters"):
    fig, ax = _fig()
    ax.text(0.5, 0.5, message, ha="center", va="center", fontsize=11)
    ax.set_title(title, fontweight="bold")
    ax.axis("off")
    return fig


def _top(df, col, n):
    return df[col].value_counts().nlargest(n).index


def pie_chart(df, cat, n=8):
    title = f"Share of Records by {cat}"

    if df.empty or cat not in df:
        return _empty(title)

    counts = df[cat].dropna().astype(str).value_counts()

    if counts.empty:
        return _empty(title)

    if len(counts) > n:
        top = counts.nlargest(n)
        others = counts.iloc[n:].sum()
        counts = pd.concat([top, pd.Series({"Others": others})])

    fig, ax = _fig(8, 6)

    wedges, texts, autotexts = ax.pie(
        counts.values,
        labels=None,
        autopct=lambda p: f"{p:.1f}%" if p >= 3 else "",
        startangle=90,
        counterclock=False,
        pctdistance=0.72,
        colors=sns.color_palette(PALETTE, len(counts)),
        wedgeprops={
            "edgecolor": "white",
            "linewidth": 1.8
        },
        textprops={"fontsize": 9}
    )

    ax.legend(
        wedges,
        [f"{name} ({value})" for name, value in counts.items()],
        title=cat.replace("_", " ").title(),
        loc="center left",
        bbox_to_anchor=(1.0, 0.5),
        fontsize=8,
        title_fontsize=9,
        frameon=False
    )

    for text in autotexts:
        text.set_fontsize(8)
        text.set_fontweight("bold")
        text.set_color("white")

    ax.set_title(title, fontweight="bold", pad=15)
    ax.axis("equal")
    fig.tight_layout()

    return fig


def histogram(df, num):
    title = f"Distribution of {num}"
    if df.empty or num not in df:
        return _empty(title)
    values = pd.to_numeric(df[num], errors="coerce").dropna()
    if values.empty:
        return _empty(title)
    fig, ax = _fig()
    sns.histplot(values, bins=30, kde=len(values) > 1, color=ACCENT, ax=ax)
    ax.axvline(values.mean(), color="red", ls="--", label=f"Mean = {values.mean():.2f}")
    ax.set(title=title, xlabel=num, ylabel="Number of records")
    ax.title.set_fontweight("bold")
    ax.legend()
    return fig



def line_chart(df, date_col, num):
    title = f"Average {num} per Year"
    if df.empty or date_col not in df or num not in df:
        return _empty(title)

    source = df[date_col]
    if pd.api.types.is_numeric_dtype(source):
        years = pd.to_numeric(source, errors="coerce")
        years = years.where(years.between(1000, 2200))
    else:
        years = pd.to_datetime(source, errors="coerce").dt.year

    values = pd.to_numeric(df[num], errors="coerce")
    work = pd.DataFrame({"year": years, "value": values}).dropna()
    if work.empty:
        return _empty(title)

    group = work.groupby("year")["value"].mean()
    fig, ax = _fig()
    ax.plot(group.index, group.values, marker="o", color=ACCENT, lw=2)
    ax.set(title=title, xlabel="Year", ylabel=f"Mean {num}")
    ax.title.set_fontweight("bold")
    return fig




def bar_chart(df, cat, num):
    title = f"Average {num} by {cat}"
    if df.empty or cat not in df or num not in df or cat == num:
        return _empty(title)

    work = df[[cat, num]].copy()
    work[num] = pd.to_numeric(work[num], errors="coerce")
    work = work.dropna()
    if work.empty:
        return _empty(title)

    agg = work.groupby(cat)[num].mean().sort_values(ascending=False).head(12)
    fig, ax = _fig()
    sns.barplot(x=agg.values, y=agg.index, color=ACCENT, ax=ax)
    ax.set(title=title, xlabel=f"Mean {num}", ylabel=cat)
    ax.title.set_fontweight("bold")
    return fig



def scatter_plot(df, x, y, hue):
    title = f"{y} vs {x}"
    if df.empty or any(c not in df for c in (x, y, hue)):
        return _empty(title)
    if x == y:
        return _empty("Select different X and Y columns for Scatter Plot")
    if hue == x or hue == y:
        return _empty("Select a different category for Scatter Plot")
    work = df[[x, y, hue]].copy()
    work[x] = pd.to_numeric(work[x], errors="coerce")
    work[y] = pd.to_numeric(work[y], errors="coerce")
    work = work.dropna(subset=[x, y])
    if work.empty:
        return _empty(title)
    sample = work.sample(min(len(work), 3000), random_state=1)
    fig, ax = _fig()
    sns.scatterplot(data=sample, x=x, y=y, hue=hue, palette=PALETTE, alpha=0.6, s=18, ax=ax)
    ax.set_title(title, fontweight="bold")
    ax.legend(title=hue, fontsize=7, loc="best")
    return fig


def box_plot(df, cat, num):
    title = f"{num} Spread by {cat}"
    if df.empty or cat not in df or num not in df:
        return _empty(title)
    if cat == num:
        return _empty(title, "Choose different category and numeric columns")
    work = df[[cat, num]].copy()
    work[num] = pd.to_numeric(work[num], errors="coerce")
    work = work.dropna()
    if work.empty:
        return _empty(title)
    top_values = work[cat].value_counts().nlargest(10).index
    work = work[work[cat].isin(top_values)]
    fig, ax = _fig()
    sns.boxplot(data=work, x=cat, y=num, hue=cat, palette=PALETTE, legend=False, ax=ax)
    ax.set(title=title, xlabel=cat, ylabel=num)
    ax.title.set_fontweight("bold")
    plt.setp(ax.get_xticklabels(), rotation=25, ha="right", fontsize=9)
    fig.subplots_adjust(bottom=0.24)
    return fig


def heatmap(df, cols):
    """Correlation heatmap that is independent of scatter-plot selections."""
    title = "Correlation Matrix"
    if df.empty:
        return _empty(title)
    valid_cols = [col for col in cols if col in df.columns]
    if len(valid_cols) < 2:
        return _empty(title, "Select at least two numeric columns")
    numeric = df[valid_cols].apply(pd.to_numeric, errors="coerce")
    # Remove columns that have no usable values or no variation.
    numeric = numeric.dropna(axis=1, how="all")
    numeric = numeric.loc[:, numeric.nunique(dropna=True) > 1]
    if numeric.shape[1] < 2 or len(numeric) < 3:
        return _empty(title, "Not enough valid numeric data for correlation")
    corr = numeric.corr(method="pearson", min_periods=3)
    corr = corr.dropna(axis=0, how="all").dropna(axis=1, how="all")
    if corr.shape[0] < 2 or corr.shape[1] < 2:
        return _empty(title, "Not enough overlapping numeric values")
    fig, ax = _fig(7, 5)
    sns.heatmap(
        corr, annot=True, fmt=".2f", cmap="coolwarm", center=0,
        vmin=-1, vmax=1, annot_kws={"size": 7}, ax=ax
    )
    ax.set_title(title, fontweight="bold")
    return fig



def area_chart(df, date_col, num_cat=None):
    title = "Cumulative Records Over Time"
    if df.empty or date_col not in df:
        return _empty(title)

    source = df[date_col]
    if pd.api.types.is_numeric_dtype(source):
        years = pd.to_numeric(source, errors="coerce")
        years = years.where(years.between(1000, 2200))
    else:
        years = pd.to_datetime(source, errors="coerce").dt.year

    years = years.dropna()
    if years.empty:
        return _empty(title)

    group = years.value_counts().sort_index().cumsum()
    fig, ax = _fig()
    ax.fill_between(group.index, group.values, color=ACCENT, alpha=0.35)
    ax.plot(group.index, group.values, color=ACCENT, lw=2)
    ax.set(title=title, xlabel="Year", ylabel="Cumulative records")
    ax.title.set_fontweight("bold")
    return fig




def count_plot(df, cat):
    title = f"Number of Records per {cat}"
    if df.empty or cat not in df:
        return _empty(title)

    work = df[cat].dropna()
    if work.empty:
        return _empty(title)

    order = work.value_counts().index[:12]
    fig, ax = _fig()
    sns.countplot(x=work, order=order, color=ACCENT, ax=ax)
    ax.set(title=title, xlabel=cat, ylabel="Count")
    ax.title.set_fontweight("bold")
    plt.setp(ax.get_xticklabels(), rotation=25, ha="right", fontsize=9)
    fig.subplots_adjust(bottom=0.24)
    return fig



def violin_plot(df, cat, num):
    title = f"{num} Density by {cat}"
    if df.empty or cat not in df or num not in df:
        return _empty(title)
    if cat == num:
        return _empty(title, "Choose different category and numeric columns")
    work = df[[cat, num]].copy()
    work[num] = pd.to_numeric(work[num], errors="coerce")
    work = work.dropna()
    if work.empty:
        return _empty(title)
    top_values = work[cat].value_counts().nlargest(8).index
    work = work[work[cat].isin(top_values)]
    fig, ax = _fig()
    sns.violinplot(data=work, x=cat, y=num, hue=cat, palette=PALETTE, legend=False, inner="quartile", ax=ax)
    ax.set(title=title, xlabel=cat, ylabel=num)
    ax.title.set_fontweight("bold")
    plt.setp(ax.get_xticklabels(), rotation=25, ha="right", fontsize=9)
    fig.subplots_adjust(bottom=0.24)
    return fig


def bubble_chart(df, x, y, size, hue):
    """Bonus chart."""
    title = f"{y} vs {x} (bubble size = {size})"
    if df.empty or any(c not in df for c in (x, y, size, hue)):
        return _empty(title)
    if len({x, y, size, hue}) < 4:
        return _empty(title, "Choose different columns for X, Y, Size and Category")
    work = df[[x, y, size, hue]].copy()
    for col in (x, y, size):
        work[col] = pd.to_numeric(work[col], errors="coerce")
    work = work.dropna(subset=[x, y, size])
    if work.empty:
        return _empty(title)
    sample = work.sample(min(len(work), 400), random_state=1)
    fig, ax = _fig()
    sns.scatterplot(
        data=sample, x=x, y=y, size=size, hue=hue, sizes=(15, 300),
        palette=PALETTE, alpha=0.5, ax=ax
    )
    ax.set_title(title, fontweight="bold")
    ax.legend(fontsize=6, ncol=2)
    return fig
