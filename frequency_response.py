import numpy as np
import matplotlib

# Use a non-interactive backend so the PNG is generated reliably
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from scipy.signal import freqz
from pathlib import Path


# ============================================================
# FILTER COEFFICIENTS
# ============================================================

# Floating-point coefficients used for the IIR filter
b0 = 0.0674552739
b1 = 0.1349105478
b2 = 0.0674552739

# Standard IIR denominator:
#
# H(z) =
# (b0 + b1 z^-1 + b2 z^-2)
# --------------------------------
# (1 + a1 z^-1 + a2 z^-2)
#
a1 = -1.1429805025
a2 = 0.4128015981

b = np.array([b0, b1, b2], dtype=np.float64)
a = np.array([1.0, a1, a2], dtype=np.float64)


# ============================================================
# CALCULATE FREQUENCY RESPONSE
# ============================================================

frequency, response = freqz(
    b,
    a,
    worN=2048
)

normalized_frequency = frequency / np.pi

magnitude = np.abs(response)

magnitude_db = 20 * np.log10(
    np.maximum(magnitude, 1e-12)
)


# ============================================================
# PRINT CHECK VALUES
# ============================================================

print("Frequency Response Calculation")
print("--------------------------------")

print("Number of frequency points :", len(normalized_frequency))

print(
    "Minimum magnitude (dB)     :",
    np.min(magnitude_db)
)

print(
    "Maximum magnitude (dB)     :",
    np.max(magnitude_db)
)

print(
    "DC magnitude (dB)          :",
    magnitude_db[0]
)


# ============================================================
# OUTPUT DIRECTORY
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

PLOTS_DIR = PROJECT_ROOT / "results" / "plots"

PLOTS_DIR.mkdir(
    parents=True,
    exist_ok=True
)

output_file = PLOTS_DIR / "frequency_response.png"


# ============================================================
# CREATE PLOT
# ============================================================

fig, ax = plt.subplots(figsize=(9, 5))

ax.plot(
    normalized_frequency,
    magnitude_db
)

ax.set_xlabel("Normalized Frequency (×π rad/sample)")
ax.set_ylabel("Magnitude (dB)")
ax.set_title("IIR Filter Frequency Response")

ax.set_xlim(0, 1)

# Give the plot a useful vertical range
upper_limit = np.ceil(np.max(magnitude_db) + 5)
lower_limit = np.floor(np.min(magnitude_db) - 5)

ax.set_ylim(
    max(-100, lower_limit),
    upper_limit
)

ax.grid(True)

fig.tight_layout()

fig.savefig(
    output_file,
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)


print()
print("Frequency response saved to:")
print(output_file)