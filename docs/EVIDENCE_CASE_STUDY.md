# East Africa SDG pipeline: when year-on-year change is misleading

**Research case study | 1 January 2027 | Muchiri Collins Kamama**

**Evidence status:** Executed actual feature code with synthetic indicator values; limitations reproduced. Independent portfolio work; no institutional endorsement or measured client benefit is implied.

## Research question

Can a transparent SDG pipeline produce valid comparable changes when country series include missing years and zero baselines?

## Problem and significance

Policy analysts need comparability, clear provenance and valid time-series indicators. A plausible trend number can be misleading if periods or denominators differ.

## Methodology and comparison

Use five invented observations across two fictitious country codes and one synthetic indicator. Run the actual compute_features function with contiguous years, a missing year and zero baseline. Compare expected percentage change to reported value and identify non-finite results. Do not interpret these as official SDG estimates.

## Architecture and design decisions

Raw archive -> ingestion/provenance -> cleaning (numeric coercion and same-indicator mean imputation) -> feature engineering -> baseline models -> validation -> insight and BI exports. The orchestrator invokes eight stages; this experiment targets features only.

## Reproducible experiment

Clone this repository, check out the commit containing this case study, use a clean Python 3.10+ environment, and run from the repository root. Python 3.11/3.12 or later compatible dependencies are recommended; the local SDG run used pandas 2.2.3 and the DQ run used openpyxl 3.1.5. All data used here are fictional. 

```bash
python -m pip install pandas
python docs/evidence_experiment.py
```

See [experiment source](evidence_experiment.py). Capture the output, dependency versions and commit SHA. Compare the JSON values with the baseline below; differences require investigation, not silent updating.

## Results and interpretation

For 100 to 110 over one year, the observed change is 10%. For 110 to 121 over two years, the existing code also outputs 10% under the YoY name. A zero baseline produces a non-finite value, and the first row in each series has no change (2 rows). The synthetic experiment reproduces two interpretation defects.

Observed output, executed locally on 1 January 2027:

```json
{
  "contiguous_change_pct": 10,
  "first_rows_missing": 2,
  "gap_change_pct": 10,
  "rows": 5,
  "zero_denominator_nonfinite": true
}
```

## Limitations and ethical boundaries

No end-to-end ingestion or model evaluation was run. Current indicator-wide mean imputation and risk labels based on the complete group may hide missingness or leak future information in temporal validation. Higher values are not inherently higher risk across SDGs. Official definitions and time series must be verified with metadata and source version.

## Improvement tracking

Preserve observation/imputation flags, explicitly check adjacent years and denominator validity, derive direction from indicator metadata, then add time-based train/test split and leakage tests. Re-run against same fixture before introducing official snapshots.

| ID | Indicator | Baseline (2027-01-01) | Proposed acceptance target | Next action |
|---|---|---|---|---|
| SDG-01 | Gap labelled YoY | 10% reported over 2 years | Missing/flagged unless annualised explicitly | Check year adjacency |
| SDG-02 | Zero baseline nonfinite | True | None in published output | Flag undefined denominator |
| SDG-03 | Metadata/provenance completeness | Not measured | 100% published series have source and version | Audit snapshot manifest |

Maintain an evidence register for each change: issue ID, hypothesis, input fixture/version, commit SHA, baseline, proposed target, observed retest, delta, pass/fail, reviewer, evidence link, date and next decision. For missing baselines record “not measured,” never zero. Keep the baseline fixed until the change is assessed. Review each release and after an approved pilot; do not present targets as achieved outcomes.

## References and traceability

- [UN SDG metadata repository](https://unstats.un.org/sdgs/metadata/)
- [Feature code](../sdg_ea_pipeline/logic/fe/feature_engineering.py)
- [Cleaning code](../sdg_ea_pipeline/logic/cleaning/clean.py)
- [Repository README](../README.md)

The experiment is deliberately small and free to run. A reproducible synthetic result demonstrates a specific technical property, not an independently audited operational outcome.
