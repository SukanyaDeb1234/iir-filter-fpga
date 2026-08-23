import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt


PROJECT_ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = PROJECT_ROOT / "results"
PLOTS_DIR = RESULTS_DIR / "plots"

PLOTS_DIR.mkdir(parents=True, exist_ok=True)


# ============================================================
# Read comparison.csv
# ============================================================

csv_file = RESULTS_DIR / "comparison.csv"

rows = []

with open(csv_file, newline="") as f:
    reader = csv.DictReader(f)

    for row in reader:
        rows.append(row)


architectures = [row["Architecture"] for row in rows]

fmax = [
    float(row["Fmax_MHz"])
    for row in rows
]


# ============================================================
# Fmax comparison
# ============================================================

plt.figure(figsize=(9, 5))

plt.bar(architectures, fmax)

plt.ylabel("Fmax (MHz)")
plt.xlabel("Architecture")
plt.title("Post-Route / Reported Fmax Comparison")

plt.xticks(rotation=20, ha="right")

plt.tight_layout()

plt.savefig(
    PLOTS_DIR / "fmax_comparison.png",
    dpi=300
)

plt.close()


# ============================================================
# Resource comparison
# ============================================================

lut = [int(row["LUT"]) for row in rows]
ff = [int(row["FF"]) for row in rows]
dsp = [int(row["DSP"]) for row in rows]

x = range(len(architectures))

width = 0.25

plt.figure(figsize=(10, 5))

plt.bar(
    [i - width for i in x],
    lut,
    width=width,
    label="LUT"
)

plt.bar(
    list(x),
    ff,
    width=width,
    label="FF"
)

plt.bar(
    [i + width for i in x],
    dsp,
    width=width,
    label="DSP"
)

plt.xlabel("Architecture")
plt.ylabel("Resource Count")
plt.title("FPGA Resource Comparison")

plt.xticks(
    list(x),
    architectures,
    rotation=20,
    ha="right"
)

plt.legend()

plt.tight_layout()

plt.savefig(
    PLOTS_DIR / "resource_comparison.png",
    dpi=300
)

plt.close()


print("Plots generated successfully.")

print(
    "Fmax plot:",
    PLOTS_DIR / "fmax_comparison.png"
)

print(
    "Resource plot:",
    PLOTS_DIR / "resource_comparison.png"
)