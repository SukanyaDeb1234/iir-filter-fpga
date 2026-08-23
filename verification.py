import numpy as np

from reference_model import df1_filter, df2t_filter
from fixed_point import (
    quantize_signal,
    dequantize_signal,
    wrap_signed16
)


# ============================================================
# ERROR METRICS
# ============================================================

def calculate_metrics(
    reference: np.ndarray,
    test: np.ndarray
) -> dict:
    """
    Calculate maximum error, MSE, RMSE and SNR.
    """

    reference = np.asarray(reference, dtype=np.float64)
    test = np.asarray(test, dtype=np.float64)

    error = reference - test

    max_error = np.max(np.abs(error))

    mse = np.mean(error ** 2)

    rmse = np.sqrt(mse)

    signal_power = np.mean(reference ** 2)

    error_power = np.mean(error ** 2)

    if error_power == 0:
        snr = np.inf
    else:
        snr = 10 * np.log10(
            signal_power / error_power
        )

    different_samples = np.sum(
        np.abs(error) != 0
    )

    return {
        "max_error": max_error,
        "mse": mse,
        "rmse": rmse,
        "snr_db": snr,
        "different_samples": int(different_samples)
    }


# ============================================================
# FLOATING-POINT DF-I VS DF-II-T
# ============================================================

def compare_df1_df2t(x: np.ndarray) -> dict:

    y_df1 = df1_filter(x)
    y_df2t = df2t_filter(x)

    metrics = calculate_metrics(
        y_df1,
        y_df2t
    )

    return metrics


# ============================================================
# FIXED-POINT INPUT GENERATION
# ============================================================

def generate_fixed_input(
    x_float: np.ndarray
) -> np.ndarray:
    """
    Generate Q1.15 input samples.
    """

    return quantize_signal(x_float)


# ============================================================
# PRINT METRICS
# ============================================================

def print_metrics(title: str, metrics: dict) -> None:

    print(title)
    print("-" * len(title))

    print(
        f"Maximum error : "
        f"{metrics['max_error']:.10f}"
    )

    print(
        f"MSE           : "
        f"{metrics['mse']:.10e}"
    )

    print(
        f"RMSE          : "
        f"{metrics['rmse']:.10f}"
    )

    print(
        f"SNR           : "
        f"{metrics['snr_db']:.2f} dB"
    )

    print(
        f"Different samples : "
        f"{metrics['different_samples']}"
    )


# ============================================================
# MAIN TEST
# ============================================================

if __name__ == "__main__":

    # Reproducible test signal
    rng = np.random.default_rng(1234)

    x = rng.uniform(
        -0.8,
        0.8,
        1000
    )

    # Floating-point comparison
    metrics = compare_df1_df2t(x)

    print_metrics(
        "DF-I vs DF-II-T Verification",
        metrics
    )