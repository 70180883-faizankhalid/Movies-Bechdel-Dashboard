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
    fig, ax = plt.subplots(figsize=(w, h))
    return fig, ax


def _empty(title):
    fig, ax = _fig()
    ax.text(0.5, 0.5, "No data for current filters", ha="center", va="center", fontsize=12)
    ax.set_title(title, fontweight="bold"); ax.axis("off")
    return fig


def _top(df, col, n):
    return df[col].value_counts().nlargest(n).index


def pie_chart(df, cat, n=6):
    t = f"Share of Movies by {cat}"
    if df.empty: return _empty(t)
    counts = df[cat].value_counts()
    if len(counts) > n:
        top = counts.nlargest(n)
        counts = pd.concat([top, pd.Series({"other": counts.iloc[n:].sum()})])
    fig, ax = _fig()
    _, _, autotexts = ax.pie(counts, labels=counts.index, autopct="%1.1f%%", startangle=90,
                             colors=sns.color_palette(PALETTE, len(counts)), wedgeprops={"edgecolor": "white"},
                             pctdistance=0.78)
    for t_ in autotexts:  # white box behind % so it is readable on dark and light slices
        t_.set_fontsize(8)
        t_.set_bbox(dict(facecolor="white", alpha=0.8, edgecolor="none", pad=1.5))
    ax.set_title(t, fontweight="bold")
    return fig


def histogram(df, num):
    t = f"Distribution of {num}"
    if df.empty: return _empty(t)
    fig, ax = _fig()
    sns.histplot(df[num], bins=30, kde=True, color=ACCENT, ax=ax)
    ax.axvline(df[num].mean(), color="red", ls="--", label=f"Mean = {df[num].mean():.2f}")
    ax.set(title=t, xlabel=num, ylabel="Number of movies"); ax.title.set_fontweight("bold")
    ax.legend()
    return fig


def line_chart(df, date_col, num):
    t = f"Average {num} per Year"
    if df.empty: return _empty(t)
    grp = df.groupby(df[date_col].dt.year)[num].agg(["mean", "count"])
    g = grp[grp["count"] >= 5]["mean"]  # years with 5+ movies only (avoids misleading spikes)
    if g.empty: g = grp["mean"]
    fig, ax = _fig()
    ax.plot(g.index, g.values, marker="o", color=ACCENT, lw=2, label=f"Mean {num} (years with 5+ movies)")
    ax.set(title=t, xlabel="Year", ylabel=f"Mean {num}"); ax.title.set_fontweight("bold")
    ax.legend()
    return fig


def bar_chart(df, cat, num):
    t = f"Average {num} by {cat}"
    if df.empty: return _empty(t)
    agg = df.groupby(cat)[num].agg(["mean", "count"])
    big = agg[agg["count"] >= 5]  # groups with 5+ movies only
    g = (big if not big.empty else agg)["mean"].sort_values(ascending=False).head(12)
    fig, ax = _fig()
    sns.barplot(x=g.values, y=g.index, hue=g.index, palette=PALETTE, legend=False, ax=ax)
    ax.set(title=t, xlabel=f"Mean {num}", ylabel=cat); ax.title.set_fontweight("bold")
    return fig


def scatter_plot(df, x, y, hue):
    t = f"{y} vs {x}"
    if df.empty: return _empty(t)
    d = df.sample(min(len(df), 3000), random_state=1)
    fig, ax = _fig()
    sns.scatterplot(data=d, x=x, y=y, hue=hue, palette=PALETTE, alpha=0.6, s=18, ax=ax)
    ax.set_title(t, fontweight="bold")
    ax.legend(title=hue, fontsize=7, loc="best")
    return fig


def box_plot(df, cat, num):
    t = f"{num} Spread by {cat}"
    if df.empty: return _empty(t)
    d = df[df[cat].isin(_top(df, cat, 10))]
    fig, ax = _fig()
    sns.boxplot(data=d, x=cat, y=num, hue=cat, palette=PALETTE, legend=False, ax=ax)
    ax.set(title=t, xlabel=cat, ylabel=num); ax.title.set_fontweight("bold")
    plt.setp(ax.get_xticklabels(), rotation=30, ha="right")
    return fig


def heatmap(df, cols):
    t = "Correlation Matrix"
    if len(df) < 3: return _empty(t)
    fig, ax = _fig(7, 5)
    sns.heatmap(df[cols].corr(), annot=True, fmt=".2f", cmap="coolwarm", center=0,
                annot_kws={"size": 7}, ax=ax)
    ax.set_title(t, fontweight="bold")
    return fig


def area_chart(df, date_col, num_cat=None):
    t = "Cumulative Movies Released Over Time"
    if df.empty: return _empty(t)
    g = df.groupby(df[date_col].dt.year).size().cumsum()
    fig, ax = _fig()
    ax.fill_between(g.index, g.values, color=ACCENT, alpha=0.35)
    ax.plot(g.index, g.values, color=ACCENT, lw=2, label="Cumulative movies")
    ax.set(title=t, xlabel="Year", ylabel="Cumulative number of movies"); ax.title.set_fontweight("bold")
    ax.legend()
    return fig


def count_plot(df, cat):
    t = f"Number of Movies per {cat}"
    if df.empty: return _empty(t)
    fig, ax = _fig()
    sns.countplot(data=df, y=cat, hue=cat, order=df[cat].value_counts().index[:12],
                  palette=PALETTE, legend=False, ax=ax)
    ax.set(title=t, xlabel="Count", ylabel=cat); ax.title.set_fontweight("bold")
    return fig


def violin_plot(df, cat, num):
    t = f"{num} Density by {cat}"
    if df.empty: return _empty(t)
    d = df[df[cat].isin(_top(df, cat, 8))]
    fig, ax = _fig()
    sns.violinplot(data=d, x=cat, y=num, hue=cat, palette=PALETTE, legend=False, inner="quartile", ax=ax)
    ax.set(title=t, xlabel=cat, ylabel=num); ax.title.set_fontweight("bold")
    plt.setp(ax.get_xticklabels(), rotation=30, ha="right")
    return fig


def bubble_chart(df, x, y, size, hue):
    """Bonus chart."""
    t = f"{y} vs {x} (bubble size = {size})"
    if df.empty: return _empty(t)
    d = df.sample(min(len(df), 400), random_state=1)
    fig, ax = _fig()
    sns.scatterplot(data=d, x=x, y=y, size=size, hue=hue, sizes=(15, 300),
                    palette=PALETTE, alpha=0.5, ax=ax)
    ax.set_title(t, fontweight="bold"); ax.legend(fontsize=6, ncol=2)
    return fig
