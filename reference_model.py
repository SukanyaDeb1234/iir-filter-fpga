import numpy as np


# ============================================================
# IIR FILTER COEFFICIENTS
# ============================================================

# Q2.14 values used in the RTL
Q = 14
SCALE_Q214 = 2 ** Q

B0 = 1105 / SCALE_Q214
B1 = 2210 / SCALE_Q214
B2 = 1105 / SCALE_Q214

# Sign convention used by the RTL:
#
# s1[n] = B1*x[n] + A1*y[n] + s2[n-1]
# s2[n] = B2*x[n] + A2*y[n]
#
# Therefore these are the signed recurrence coefficients.
A1 = -18727 / SCALE_Q214
A2 = 6763 / SCALE_Q214


# ============================================================
# DF-I REFERENCE MODEL
# ============================================================

def df1_filter(x: np.ndarray) -> np.ndarray:
    """
    Floating-point Direct Form-I IIR filter.

    Parameters
    ----------
    x : np.ndarray
        Input samples.

    Returns
    -------
    np.ndarray
        Floating-point output samples.
    """

    x = np.asarray(x, dtype=np.float64)

    y = np.zeros_like(x)

    x1 = 0.0
    x2 = 0.0
    y1 = 0.0
    y2 = 0.0

    for n in range(len(x)):

        y0 = (
            B0 * x[n]
            + B1 * x1
            + B2 * x2
            + A1 * y1
            + A2 * y2
        )

        y[n] = y0

        x2 = x1
        x1 = x[n]

        y2 = y1
        y1 = y0

    return y


# ============================================================
# DF-II TRANSPOSED REFERENCE MODEL
# ============================================================

def df2t_filter(x: np.ndarray) -> np.ndarray:
    """
    Floating-point Direct Form-II Transposed IIR filter.
    """

    x = np.asarray(x, dtype=np.float64)

    y = np.zeros_like(x)

    s1 = 0.0
    s2 = 0.0

    for n in range(len(x)):

        y0 = B0 * x[n] + s1

        s1_new = (
            B1 * x[n]
            + A1 * y0
            + s2
        )

        s2_new = (
            B2 * x[n]
            + A2 * y0
        )

        y[n] = y0

        s1 = s1_new
        s2 = s2_new

    return y


# ============================================================
# SIMPLE TEST
# ============================================================

if __name__ == "__main__":

    test_input = np.array(
        [0.0, 0.1, 0.2, 0.3, 0.2, 0.1],
        dtype=np.float64
    )

    y_df1 = df1_filter(test_input)
    y_df2t = df2t_filter(test_input)

    print("DF-I output:")
    print(y_df1)

    print("\nDF-II-T output:")
    print(y_df2t)
    