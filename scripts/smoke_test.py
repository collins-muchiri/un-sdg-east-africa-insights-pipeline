"""Offline import smoke test for sdg_ea_pipeline modules."""
import sys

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
