import numpy as np


# ============================================================
# FIXED-POINT PARAMETERS
# ============================================================

DATA_BITS = 16
DATA_FRAC_BITS = 15

COEFF_FRAC_BITS = 14

DATA_SCALE = 2 ** DATA_FRAC_BITS
COEFF_SCALE = 2 ** COEFF_FRAC_BITS

DATA_MIN = -(2 ** (DATA_BITS - 1))
DATA_MAX = (2 ** (DATA_BITS - 1)) - 1


# ============================================================
# SIGNED 16-BIT WRAP
# ============================================================

def wrap_signed16(value: int) -> int:
    """
    Wrap an integer to signed 16-bit two's-complement range.
    """

    value = int(value) & 0xFFFF

    if value >= 0x8000:
        value -= 0x10000

    return value


# ============================================================
# Q1.15 CONVERSION
# ============================================================

def float_to_q15(value: float) -> int:
    """
    Convert floating-point value to signed Q1.15 integer.
    """

    scaled = int(np.round(value * DATA_SCALE))

    return wrap_signed16(scaled)


def q15_to_float(value: int) -> float:
    """
    Convert signed Q1.15 integer back to floating point.
    """

    value = wrap_signed16(value)

    return value / DATA_SCALE


# ============================================================
# Q2.14 CONVERSION
# ============================================================

def float_to_q214(value: float) -> int:
    """
    Convert floating-point coefficient to Q2.14 integer.
    """

    return int(np.round(value * COEFF_SCALE))


def q214_to_float(value: int) -> float:
    """
    Convert Q2.14 coefficient back to floating point.
    """

    return int(value) / COEFF_SCALE


# ============================================================
# FIXED-POINT QUANTIZATION OF ARRAYS
# ============================================================

def quantize_signal(x: np.ndarray) -> np.ndarray:
    """
    Convert a floating-point signal to Q1.15.
    """

    x = np.asarray(x, dtype=np.float64)

    result = np.round(x * DATA_SCALE).astype(np.int64)

    result = np.clip(
        result,
        DATA_MIN,
        DATA_MAX
    )

    return result.astype(np.int16)


def dequantize_signal(x: np.ndarray) -> np.ndarray:
    """
    Convert Q1.15 integer signal to floating point.
    """

    return np.asarray(x, dtype=np.float64) / DATA_SCALE


# ============================================================
# SATURATION
# ============================================================

def saturate_signed16(value: int) -> int:
    """
    Saturate to signed 16-bit range.
    """

    value = int(value)

    if value > DATA_MAX:
        return DATA_MAX

    if value < DATA_MIN:
        return DATA_MIN

    return value