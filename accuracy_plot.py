import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PLOTS_DIR = PROJECT_ROOT / "results" / "plots"
PLOTS_DIR.mkdir(parents=True, exist_ok=True)

architectures = [
    "Unfolded DF-I",
    "Unfolded DF-II-T"
]

max_error_lsb = [
    5,
    4
]

snr_db = [
    73.95,
    74.94
]

# Maximum fixed-point error
plt.figure(figsize=(8, 5))
plt.bar(architectures, max_error_lsb)
plt.ylabel("Maximum Error (LSB)")
plt.title("Fixed-Point Maximum Error")
plt.tight_layout()
plt.savefig(
    PLOTS_DIR / "accuracy_comparison.png",
    dpi=300,
    bbox_inches="tight"
)
plt.close()

# SNR
plt.figure(figsize=(8, 5))
plt.bar(architectures, snr_db)
plt.ylabel("SNR (dB)")
plt.title("Fixed-Point Accuracy Comparison")
plt.tight_layout()
plt.savefig(
    PLOTS_DIR / "snr_comparison.png",
    dpi=300,
    bbox_inches="tight"
)
plt.close()

print("Accuracy plots generated successfully.")
print(PLOTS_DIR / "accuracy_comparison.png")
print(PLOTS_DIR / "snr_comparison.png")