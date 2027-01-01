"""Exercise the actual feature implementation on fictional indicator values."""
import json
import math
import sys
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sdg_ea_pipeline" / "logic" / "fe"))
from feature_engineering import compute_features

df = pd.DataFrame([
    ("AAA", "SYNTH", 2020, 100), ("AAA", "SYNTH", 2021, 110),
    ("AAA", "SYNTH", 2023, 121), ("BBB", "SYNTH", 2020, 0),
    ("BBB", "SYNTH", 2021, 10),
], columns=["country", "indicator_code", "year", "target_value"])
out = compute_features(df)
a = out[out.country == "AAA"]
b = out[out.country == "BBB"]
assert math.isclose(a.iloc[1].yoy_change, 10)
assert pd.isna(b.iloc[0].yoy_change)
# Explicit regression observations: gaps and zero denominator require policy.
print(json.dumps({"rows": len(out), "contiguous_change_pct": round(float(a.iloc[1].yoy_change), 2), "gap_change_pct": round(float(a.iloc[2].yoy_change), 2), "zero_denominator_nonfinite": not math.isfinite(b.iloc[1].yoy_change), "first_rows_missing": int(out.groupby("country").head(1).yoy_change.isna().sum())}, sort_keys=True))
