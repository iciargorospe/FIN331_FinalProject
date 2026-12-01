"""Independently verify one full-sample anomaly from *original* OpenAP downloads.

This deliberately does not use the saved panel to calculate counts or means.
It checks the raw-to-full-sample transformation (audit M1), using BM as a
predeclared example. Requires Open Asset Pricing network access.
"""
from __future__ import annotations

import math
from pathlib import Path

import openassetpricing as oap
import pandas as pd

ROOT = Path(__file__).resolve().parent
RELEASE = 202610
SIGNAL = "BM"
SUMMARY = ROOT / "outputs" / "full_sample_summary.csv"

openap = oap.OpenAP(RELEASE)
doc = openap.dl_signal_doc("pandas")
selected = doc.loc[doc["Acronym"] == SIGNAL]
assert len(selected) == 1, "Expected exactly one BM metadata record"
info = selected.iloc[0]
assert info["Cat.Signal"] == "Predictor"
sample_start = int(info["SampleStartYear"])
sample_end = int(info["SampleEndYear"])
publication_year = int(info["Year"])

# Download portfolio returns directly, independently of build_full_sample.py.
portfolio = openap.dl_port("op", "pandas", [SIGNAL])
returns = portfolio.loc[
    (portfolio["signalname"] == SIGNAL) & (portfolio["port"] == "LS"),
    ["date", "ret"],
].copy()
returns["date"] = pd.to_datetime(returns["date"], errors="raise")
returns["ret"] = pd.to_numeric(returns["ret"], errors="raise")
assert not returns["date"].dt.to_period("M").duplicated().any()
assert returns["ret"].notna().all()

original = []
gap = []
post = []
for record in returns.itertuples(index=False):
    year = record.date.year
    if sample_start <= year <= sample_end:
        original.append(float(record.ret))
    elif sample_end < year < publication_year:
        gap.append(float(record.ret))
    elif year > publication_year:
        post.append(float(record.ret))
    # Other observations are intentionally excluded.

assert len(original) >= 24 and len(post) >= 24, "BM must be eligible"
saved = pd.read_csv(SUMMARY)
bm = saved.loc[saved["signalname"] == SIGNAL]
assert len(bm) == 1, "Expected exactly one full-sample BM summary"
bm = bm.iloc[0]

checks = [
    ("original", original, "original_months", "original_mean_pct"),
    ("gap", gap, "gap_months", "gap_mean_pct"),
    ("post", post, "post_months", "post_mean_pct"),
]
for label, monthly, count_field, mean_field in checks:
    assert len(monthly) == int(bm[count_field]), (
        label, len(monthly), int(bm[count_field])
    )
    if monthly:
        hand_mean = sum(monthly) / len(monthly)
        assert math.isclose(
            hand_mean, float(bm[mean_field]), rel_tol=1e-9, abs_tol=1e-9
        ), (label, hand_mean, float(bm[mean_field]))
    print(f"PASS: BM {label}: {len(monthly)} raw monthly observations")

assert math.isclose(
    (sum(post)/len(post)) - (sum(original)/len(original)),
    float(bm["change_pp"]), rel_tol=1e-9, abs_tol=1e-9
)
print("PASS: Independent raw OpenAP full-sample sample counts, means, and change")
