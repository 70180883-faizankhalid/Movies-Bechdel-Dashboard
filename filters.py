"""filters.py - data loading, cleaning and filtering (Pandas backend)."""
from __future__ import annotations
import html
import numpy as np
import pandas as pd

DATE_HINTS = ("date", "time", "releas")


def load_raw(path: str) -> pd.DataFrame:
    return pd.read_csv(path)


def clean_data(raw: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Clean the dataset and return (clean_df, report)."""
    df = raw.copy()
    report = {"rows_raw": len(df), "cols_raw": df.shape[1]}

    # 1. consistent column names
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    report["missing_before"] = int(df.isna().sum().sum())

    # 2. drop useless columns (empty / ids / urls)
    junk = [c for c in df.columns if df[c].isna().all()] + \
           [c for c in ("poster", "code", "period_code", "decade_code", "imdb_id") if c in df.columns]
    df = df.drop(columns=list(dict.fromkeys(junk)))
    report["dropped_columns"] = list(dict.fromkeys(junk))

    # 3. text cleaning: trim spaces + fix HTML entities (e.g. '&amp;')
    for c in df.select_dtypes(include=["object", "string"]).columns:
        df[c] = df[c].map(lambda x: html.unescape(x).strip() if isinstance(x, str) else x).astype("string")

    # 4. rows without IMDb details are useless for analysis
    key = [c for c in ("imdb_rating", "genre") if c in df.columns]
    df = df.dropna(subset=key)

    # 5. duplicates
    report["exact_duplicates"] = int(df.duplicated().sum())
    df = df.drop_duplicates()
    if "imdb" in df.columns:
        report["duplicate_imdb_ids"] = int(df.duplicated("imdb").sum())
        df = df.drop_duplicates("imdb")

    # 6. fix inconsistent formats stored as text
    if "runtime" in df.columns:  # '89 min' -> 89
        df["runtime_min"] = pd.to_numeric(df["runtime"].str.extract(r"(\d+)")[0], errors="coerce")
    if "imdb_votes" in df.columns:  # '56,000' -> 56000
        df["imdb_votes"] = pd.to_numeric(df["imdb_votes"].str.replace(",", "", regex=False), errors="coerce")
    if "released" in df.columns:  # '01 Mar 2013' -> datetime
        df["released"] = pd.to_datetime(df["released"], format="%d %b %Y", errors="coerce")
        report["bad_dates"] = int(df["released"].isna().sum())
        df = df.dropna(subset=["released"])
        df["release_year"] = df["released"].dt.year

    # 7. simplify multi-value text columns
    df["primary_genre"] = df["genre"].str.split(",").str[0].str.strip()
    if "country" in df.columns:
        c = df["country"].str.split(",").str[0].str.strip()
        top = c.value_counts().nlargest(6).index
        df["primary_country"] = c.where(c.isin(top), "Other")
    if "rated" in df.columns:
        ok = ["G", "PG", "PG-13", "R", "NC-17"]
        df["rated"] = df["rated"].where(df["rated"].isin(ok), "Unrated/Other")
    if "binary" in df.columns:
        df["bechdel_result"] = df["binary"].str.upper().map({"PASS": "Pass", "FAIL": "Fail"})
    if "clean_test" in df.columns:
        df["bechdel_detail"] = df["clean_test"].map({
            "ok": "Passes", "men": "Talk only about men", "notalk": "Never talk to each other",
            "dubious": "Dubious", "nowomen": "Fewer than 2 women"})
    df["decade"] = (df["year"] // 10 * 10).astype(int).astype(str) + "s"

    # 8. money in millions (2013 dollars) + profit
    for src, dst in (("budget_2013", "budget_m"), ("domgross_2013", "domgross_m"), ("intgross_2013", "intgross_m")):
        if src in df.columns:
            df[dst] = (df[src] / 1e6).round(2)
    df["profit_m"] = (df["intgross_m"] - df["budget_m"]).round(2)

    # 9. remaining missing numbers -> median
    num_cols = df.select_dtypes(include=np.number).columns
    df[num_cols] = df[num_cols].fillna(df[num_cols].median())
    for c in df.select_dtypes(include=["object", "string"]).columns:
        df[c] = df[c].fillna("Unknown")
    report["missing_after"] = int(df.isna().sum().sum())

    df = df.reset_index(drop=True)
    report["rows_clean"], report["cols_clean"] = len(df), df.shape[1]
    return df, report


def column_types(df: pd.DataFrame, max_unique: int = 30) -> dict:
    """Auto-detect column roles so a different dataset can be dropped in."""
    dates = [c for c in df.columns if str(df[c].dtype).startswith("datetime")]
    date_col = dates[0] if dates else None
    numeric = [c for c in df.select_dtypes(include=np.number).columns if df[c].nunique() > 12]
    categorical = [c for c in df.columns if c != date_col and not c.endswith("_id")
                   and 1 < df[c].nunique() <= max_unique
                   and (str(df[c].dtype) in ("object", "string", "str", "category") or df[c].nunique() <= 12)]
    text = [c for c in df.select_dtypes(include=["object", "string"]).columns if df[c].nunique() > max_unique]
    return {"date": date_col, "numeric": numeric, "categorical": categorical, "text": text}


def apply_filters(df: pd.DataFrame, f: dict) -> pd.DataFrame:
    """One function feeds ALL charts + KPIs, so every filter is linked everywhere."""
    out = df
    if f.get("date_col") and f.get("date_range") and len(f["date_range"]) == 2:
        lo, hi = pd.to_datetime(f["date_range"][0]), pd.to_datetime(f["date_range"][1])
        out = out[(out[f["date_col"]] >= lo) & (out[f["date_col"]] <= hi)]
    if f.get("category_col") and f.get("category_vals"):
        out = out[out[f["category_col"]].isin(f["category_vals"])]
    if f.get("multi_col") and f.get("multi_vals"):
        out = out[out[f["multi_col"]].isin(f["multi_vals"])]
    if f.get("slider_col") and f.get("slider_range"):
        lo, hi = f["slider_range"]
        out = out[out[f["slider_col"]].between(lo, hi)]
    if f.get("search") and f.get("search_cols"):
        q = f["search"].strip().lower()
        mask = pd.Series(False, index=out.index)
        for c in f["search_cols"]:
            mask |= out[c].astype("string").str.lower().str.contains(q, na=False, regex=False)
        out = out[mask]
    return out
