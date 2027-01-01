"""Offline import smoke test for sdg_ea_pipeline modules."""
import os
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

print("Python", sys.version)
modules = [
    "sdg_ea_pipeline.config.loader",
    "sdg_ea_pipeline.logic.ingestion.ingest",
    "sdg_ea_pipeline.logic.cleaning.clean",
    "sdg_ea_pipeline.logic.fe.feature_engineering",
    "sdg_ea_pipeline.logic.models.train_baseline",
    "sdg_ea_pipeline.outputs.insights.insight_generator",
]
failed = []
for mod in modules:
    try:
        __import__(mod)
        print(f"Import {mod}: OK")
    except Exception as exc:
        print(f"Import {mod} FAILED: {exc}")
        failed.append((mod, str(exc)))
if failed:
    raise SystemExit(1)
print("All pipeline modules imported cleanly.")
