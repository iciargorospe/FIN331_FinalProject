# Run the full FIN331 project analysis pipeline

from pathlib import Path
import subprocess
import sys

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parent
OUTPUTS = ROOT / "outputs"
OUTPUTS.mkdir(exist_ok=True)

# Step 1: Run our original data notebook
print("Step 1: Building anomaly dataset...", flush=True)

notebook = nbformat.read(
    ROOT / "01_seed4_poc.ipynb", as_version=4
)

client = NotebookClient(
    notebook,
    timeout=900,
    kernel_name="python3",
    resources={"metadata": {"path": str(ROOT)}}
)

client.execute()

assert (OUTPUTS / "checkpoint1_sample.csv").exists()

# Step 2: Regenerate the original prototype summary directly from its dataset
# The finished website is built later, after the full-sample analyses.
print("Step 2: Saving five-anomaly prototype summary...", flush=True)

import pandas as pd

prototype = pd.read_csv(OUTPUTS / "checkpoint1_sample.csv")
comparison_periods = {
    "Original Sample": "Original research sample",
    "Pre-Publication Gap": "Pre-publication gap",
    "Post-Publication": "Post-publication",
}
prototype_summary = (
    prototype[prototype["period"].isin(comparison_periods)]
    .groupby(["signalname", "period"], as_index=False)
    .agg(observations=("ret", "size"), avg_monthly_return=("ret", "mean"))
)
prototype_summary["period"] = prototype_summary["period"].map(comparison_periods)
prototype_summary[["signalname", "period", "observations", "avg_monthly_return"]].to_csv(
    OUTPUTS / "period_summary.csv", index=False
)
assert (OUTPUTS / "period_summary.csv").exists()

# Step 3: Run our panel regression analysis
print("Step 3: Running panel regressions...", flush=True)

subprocess.run(
    [sys.executable, str(ROOT / "regression_analysis.py")],
    cwd=ROOT,
    check=True
)

assert (OUTPUTS / "prototype_regression_results.csv").exists()

# Step 4: Run individual anomaly significance tests
print("Step 4: Running anomaly significance tests...", flush=True)

subprocess.run(
    [sys.executable, str(ROOT / "anomaly_tests.py")],
    cwd=ROOT,
    check=True
)

assert (OUTPUTS / "prototype_anomaly_tests.csv").exists()

# Step 5: Calculate economic magnitude and trading-cost sensitivity
print("Step 5: Running economic analysis...", flush=True)

subprocess.run(
    [sys.executable, str(ROOT / "economic_analysis.py")],
    cwd=ROOT,
    check=True
)

assert (OUTPUTS / "prototype_economic_results.csv").exists()

# Step 6: Build our full-sample analysis dataset
print("Step 6: Building full-sample dataset...", flush=True)

subprocess.run(
    [sys.executable, str(ROOT / "build_full_sample.py")],
    cwd=ROOT,
    check=True
)

assert (OUTPUTS / "full_sample_analysis.csv").exists()

# Step 7: Generate full-sample descriptive results
print("Step 7: Calculating full-sample summary statistics...", flush=True)

subprocess.run(
    [sys.executable, str(ROOT / "full_sample_summary.py")],
    cwd=ROOT,
    check=True
)

assert (OUTPUTS / "full_sample_summary.csv").exists()

# Independent source-data verification: compare raw OpenAP BM portfolio returns
# directly with the corresponding full-sample summary (audit M1).
print("Verifying one full-sample strategy against original OpenAP downloads...", flush=True)
subprocess.run(
    [sys.executable, str(ROOT / "verify_full_sample_from_raw.py")],
    cwd=ROOT,
    check=True,
)

# Step 8: Run full-sample statistical significance tests
print("Step 8: Running full-sample significance tests...", flush=True)

subprocess.run(
    [sys.executable, str(ROOT / "full_sample_tests.py")],
    cwd=ROOT,
    check=True
)

assert (OUTPUTS / "full_sample_tests.csv").exists()

# Step 9: Run full-sample panel regressions
print("Step 9: Running full-sample panel regressions...", flush=True)

subprocess.run(
    [sys.executable, str(ROOT / "full_sample_regression.py")],
    cwd=ROOT,
    check=True
)

assert (OUTPUTS / "full_sample_regression.csv").exists()

# Step 10: Analyze differences across economic categories
print("Step 10: Running full-sample category analysis...", flush=True)

subprocess.run(
    [sys.executable, str(ROOT / "full_sample_categories.py")],
    cwd=ROOT,
    check=True
)

assert (OUTPUTS / "full_sample_categories.csv").exists()

# Step 11: Run equal-length sample robustness analysis
print("Step 11: Running equal-length robustness tests...", flush=True)

subprocess.run(
    [sys.executable, str(ROOT / "full_sample_robustness.py")],
    cwd=ROOT,
    check=True
)

assert (OUTPUTS / "full_sample_robustness.csv").exists()

# Step 12: Analyze full-sample economic magnitude and trading-cost sensitivity
print("Step 12: Running full-sample economic analysis...", flush=True)

subprocess.run(
    [sys.executable, str(ROOT / "full_sample_economic.py")],
    cwd=ROOT,
    check=True
)

assert (OUTPUTS / "full_sample_economic.csv").exists()

# Step 13: Test regression sensitivity to extreme monthly returns
print("Step 13: Running winsorized regression robustness check...", flush=True)

subprocess.run(
    [sys.executable, str(ROOT / "full_sample_winsorized_regression.py")],
    cwd=ROOT,
    check=True
)

assert (OUTPUTS / "full_sample_winsorized_regression.csv").exists()

# Step 14: Test sensitivity to two-way clustered standard errors
print("Step 14: Running two-way clustering robustness check...", flush=True)

subprocess.run(
    [sys.executable, str(ROOT / "full_sample_two_way_clustering.py")],
    cwd=ROOT,
    check=True
)

assert (OUTPUTS / "full_sample_two_way_clustering.csv").exists()

# Step 15: Build the final 209-anomaly website from the freshly generated results
print("Step 15: Preparing final website data...", flush=True)
subprocess.run(
    [sys.executable, str(ROOT / "prepare_data.py")],
    cwd=ROOT,
    check=True
)
assert (OUTPUTS / "website_data.json").exists()

print("Pipeline completed successfully!")
